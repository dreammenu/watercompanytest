from __future__ import annotations

from copy import deepcopy
import random
from typing import Any

from .models import EventSelection, SimulationRequest
from .seed import ASSETS, BASELINE, CHALLENGES, MODEL_LIMITATIONS, REQUIREMENTS, base_probability


ACTION_RULES = {
    "inspect": {"budget": "opex", "factor": 0.004, "condition": -0.03, "uncertainty": 0.55, "life": 0},
    "maintain": {"budget": "opex", "factor": 0.025, "condition": -0.35, "uncertainty": 0.85, "life": 0},
    "refurbish": {"budget": "capex", "factor": 0.30, "condition": -1.35, "uncertainty": 0.75, "life": 5},
    "replace": {"budget": "capex", "factor": 1.00, "condition": -5.00, "uncertainty": 0.35, "life": 0},
}


def _challenge(challenge_id: str | None) -> dict | None:
    return next((item for item in CHALLENGES if item["id"] == challenge_id), None)


def _event_map(req: SimulationRequest, challenge: dict | None) -> dict[int, list[EventSelection]]:
    events = list(req.events)
    if req.mode == "guided" and challenge:
        events.extend(EventSelection(**item) for item in challenge["events"])
    mapped: dict[int, list[EventSelection]] = {}
    for event in events:
        if event.year <= req.horizon_years:
            mapped.setdefault(event.year, []).append(event)
    return mapped


def _metric_pass(value: float, operator: str, target: float) -> bool:
    return value <= target if operator == "<=" else value >= target


def _requirement_results(metrics: dict[str, float]) -> list[dict]:
    results = []
    for requirement in REQUIREMENTS:
        value = metrics[requirement["metric"]]
        passed = value <= requirement["threshold"] if requirement["direction"] == "max" else value >= requirement["threshold"]
        if passed:
            status = "met"
        else:
            margin = abs(value - requirement["threshold"]) / max(abs(requirement["threshold"]), 1)
            status = "at-risk" if margin <= 0.25 else "breached"
        results.append({**requirement, "value": round(value, 2), "status": status})
    return results


def _asset_public(asset: dict) -> dict:
    return {
        "id": asset["id"], "name": asset["name"], "asset_type": asset["asset_type"],
        "asset_type_label": asset["asset_type_label"], "system": asset["system"],
        "age_years": round(asset["age_years"], 1),
        "estimated_condition": round(asset.get("estimated_condition", asset["condition"]), 2),
        "true_condition": round(asset["condition"], 2),
        "condition_revealed": bool(asset.get("inspected", False)),
        "criticality": asset["criticality"], "replacement_cost_m": asset["replacement_cost_m"],
        "failure_probability": round(asset["failure_probability"], 4),
        "annual_risk_m": round(asset["failure_probability"] * asset["consequence_cost_m"], 3),
        "failed_this_year": asset.get("failed_this_year", False), "last_action": asset.get("last_action"),
        "uncertainty": round(asset["uncertainty"], 2), "x": asset["x"], "y": asset["y"],
        "source_type": "simulated",
    }


def simulate(req: SimulationRequest) -> dict[str, Any]:
    challenge = _challenge(req.challenge_id)
    if req.mode == "guided" and not challenge:
        raise ValueError("Guided mode requires a valid challenge_id")

    rng = random.Random(req.random_seed)
    assets = deepcopy(ASSETS)
    by_id = {asset["id"]: asset for asset in assets}
    event_map = _event_map(req, challenge)
    policies = req.policies

    debt = BASELINE["debt_m"]
    rcv = BASELINE["regulatory_capital_value_m"]
    population = BASELINE["population"]
    leakage = BASELINE["leakage_ml_day"]
    bill = BASELINE["average_bill_gbp"]
    cumulative_capex = 0.0
    cumulative_opex = 0.0
    cumulative_failures = 0
    cumulative_deferred = 0
    timeline: list[dict] = []
    event_log: list[dict] = []
    decision_log: list[dict] = []

    requested_by_year: dict[int, list] = {}
    for intervention in req.interventions:
        requested_by_year.setdefault(intervention.year, []).append(intervention)

    for step in range(1, req.horizon_years + 1):
        year = req.start_year + step
        year_events = event_map.get(step, [])
        event_types = {event.event_type for event in year_events}
        severity = {event.event_type: event.severity for event in year_events}
        resilience = min(0.45, policies.resilience_budget_pct / 100 * 1.8)

        drought_stress = severity.get("drought", 0) * (1 - resilience)
        flood_stress = severity.get("flood", 0) * (1 - resilience)
        energy_stress = severity.get("energy_shock", 0)
        finance_stress = severity.get("financial_shock", 0)
        forced_failure = "major_failure" in event_types

        for event in year_events:
            event_log.append({
                "year": year,
                "type": event.event_type,
                "severity": event.severity,
                "message": f"{event.event_type.replace('_', ' ').title()} event applied at severity {event.severity:.2f}.",
            })

        capex_available = policies.annual_capex_budget_m
        maintenance_available = policies.annual_maintenance_budget_m
        capex_spent = policies.annual_capex_budget_m * policies.resilience_budget_pct / 100
        opex_actions = 0.0
        deferred = []
        completed = []

        interventions = sorted(requested_by_year.get(step, []), key=lambda item: (-item.priority, item.asset_id))
        for intervention in interventions:
            asset = by_id.get(intervention.asset_id)
            if not asset:
                deferred.append({"asset_id": intervention.asset_id, "action": intervention.action, "reason": "Unknown asset"})
                continue
            rule = ACTION_RULES[intervention.action]
            cost = max(0.01, asset["replacement_cost_m"] * rule["factor"])
            available = capex_available - capex_spent if rule["budget"] == "capex" else maintenance_available - opex_actions
            if cost > available + 1e-9:
                deferred.append({"asset_id": asset["id"], "asset_name": asset["name"], "action": intervention.action, "cost_m": round(cost, 3), "reason": f"Insufficient {rule['budget']} budget"})
                continue
            if rule["budget"] == "capex":
                capex_spent += cost
            else:
                opex_actions += cost
            if intervention.action == "replace":
                asset["age_years"] = 0
                asset["condition"] = 1.0
                asset["uncertainty"] = 0.04
                asset["estimated_condition"] = 1.0
                asset["inspected"] = True
            else:
                asset["condition"] = max(1.0, asset["condition"] + rule["condition"])
                asset["age_years"] = max(0, asset["age_years"] - rule["life"])
                asset["uncertainty"] *= rule["uncertainty"]
                if intervention.action == "inspect":
                    asset["estimated_condition"] = asset["condition"]
                    asset["inspected"] = True
            asset["last_action"] = {"year": year, "action": intervention.action}
            completed.append({"asset_id": asset["id"], "asset_name": asset["name"], "action": intervention.action, "cost_m": round(cost, 3), "budget": rule["budget"]})

        # Automatic inspection and risk-based maintenance use remaining OPEX capacity.
        inspection_count = round(len(assets) * policies.inspection_coverage_pct / 100)
        inspection_candidates = sorted(assets, key=lambda a: a["uncertainty"] * a["criticality"], reverse=True)[:inspection_count]
        for asset in inspection_candidates:
            cost = max(0.002, asset["replacement_cost_m"] * 0.001)
            if opex_actions + cost > maintenance_available:
                break
            opex_actions += cost
            asset["uncertainty"] *= 0.72
            asset["estimated_condition"] = asset["condition"]
            asset["inspected"] = True

        targeted_ids = {item["asset_id"] for item in completed}
        maintenance_candidates = sorted(
            (asset for asset in assets if asset["id"] not in targeted_ids),
            key=lambda a: a["failure_probability"] * a["consequence_cost_m"],
            reverse=True,
        )
        for asset in maintenance_candidates:
            cost = max(0.01, asset["replacement_cost_m"] * 0.012)
            if opex_actions + cost > maintenance_available:
                break
            opex_actions += cost
            asset["condition"] = max(1.0, asset["condition"] - 0.16)
            asset["last_action"] = {"year": year, "action": "risk-based maintenance"}

        failures = []
        unplanned_opex = 0.0
        interruptions = 5.5 + drought_stress * 4.0
        pollution_incidents = round(flood_stress * 2.5)
        water_quality_events = 0
        wastewater_failures = 0

        for asset in assets:
            asset["failed_this_year"] = False
            asset["age_years"] += 1
            system_stress = drought_stress if asset["system"] == "water" else flood_stress
            deterioration = 0.035 + 0.055 * asset["age_years"] / max(asset["design_life_years"], 1)
            deterioration *= 1 + 0.24 * system_stress
            deterioration *= max(0.72, 1 - policies.compliance_budget_m / 130)
            asset["condition"] = min(5.0, asset["condition"] + deterioration)
            pof = base_probability(asset["age_years"], asset["design_life_years"], asset["condition"])
            pof *= 1 + 0.34 * system_stress + 0.10 * asset["uncertainty"]
            asset["failure_probability"] = min(0.95, pof)

        if forced_failure:
            target = max(assets, key=lambda a: a["criticality"] * a["failure_probability"])
            target["failure_probability"] = 1.0

        for asset in assets:
            if rng.random() < asset["failure_probability"]:
                asset["failed_this_year"] = True
                asset["condition"] = min(5.0, asset["condition"] + 0.42)
                response = policies.failure_response
                response_cost = {"emergency_repair": 1.35, "isolate_and_reroute": 1.0, "defer_noncritical": 0.55}[response]
                interruption_factor = {"emergency_repair": 0.65, "isolate_and_reroute": 1.0, "defer_noncritical": 1.65}[response]
                repair = max(0.01, asset["replacement_cost_m"] * (0.025 + 0.012 * asset["criticality"]) * response_cost)
                unplanned_opex += repair
                interruptions += asset["criticality"] * (0.35 if asset["system"] == "wastewater" else 0.95) * interruption_factor
                if asset["system"] == "wastewater":
                    wastewater_failures += 1
                    if rng.random() < 0.28 + 0.08 * flood_stress:
                        pollution_incidents += 1
                elif asset["asset_type"] in {"water_treatment", "reservoir"} and rng.random() < 0.18:
                    water_quality_events += 1
                failures.append({"asset_id": asset["id"], "asset_name": asset["name"], "system": asset["system"], "repair_cost_m": round(repair, 3), "criticality": asset["criticality"], "response": response})

        population *= 1.007
        demand_multiplier = 1 + 0.045 * drought_stress - policies.demand_management_pct / 100 * min(1, step / 5)
        leakage = max(35.0, leakage * (1 - policies.leakage_reduction_pct_pa / 100) + len([f for f in failures if f["system"] == "water"]) * 0.32)
        distribution_input = population * BASELINE["per_capita_consumption_lpd"] * demand_multiplier / 1_000_000 + leakage + 47.0
        bill *= (1.025 + policies.tariff_change_pct_pa / 100)
        bill_to_income = bill / BASELINE["median_disposable_income_gbp"] * 100

        compliance_protection = min(0.75, policies.compliance_budget_m / 30)
        water_quality_events = max(0, round(water_quality_events * (1 - compliance_protection)))
        pollution_incidents = max(0, round(pollution_incidents * (1 - compliance_protection * policies.environmental_priority_pct / 100)))

        energy_multiplier = 1 + 0.20 * energy_stress
        base_opex = BASELINE["operating_cost_m"] * (1.025 ** step) * energy_multiplier
        annual_opex = base_opex + opex_actions + unplanned_opex + policies.compliance_budget_m
        annual_capex = capex_spent
        revenue = BASELINE["revenue_m"] * (population / BASELINE["population"]) * ((1 + policies.tariff_change_pct_pa / 100) ** step)
        interest = BASELINE["cash_interest_m"] * (debt / BASELINE["debt_m"]) * (1 + 0.3 * finance_stress)
        operating_cash = max(0, revenue - annual_opex - interest - 21)
        new_borrowing = max(0, annual_capex - operating_cash * 0.55)
        debt += new_borrowing - 11.8
        rcv += annual_capex - 118
        gearing = debt / max(rcv, 1) * 100

        high_risk_assets = sum(1 for asset in assets if asset["failure_probability"] * asset["consequence_cost_m"] >= 1.0)
        service_score = max(0, min(100, 100 - interruptions * 1.8 - water_quality_events * 7))
        environment_score = max(0, min(100, 100 - pollution_incidents * 7 - wastewater_failures * 1.8))
        finance_score = max(0, min(100, 100 - max(0, gearing - 55) * 2 - max(0, bill_to_income - 2.3) * 16))
        customer_score = max(0, min(100, 100 - max(0, bill_to_income - 1.8) * 18 - interruptions * 0.8))

        metrics = {
            "interruptions_minutes": round(interruptions, 2),
            "pollution_incidents": pollution_incidents,
            "water_quality_events": water_quality_events,
            "wastewater_failures": wastewater_failures,
            "high_risk_assets": high_risk_assets,
            "bill_to_income_pct": round(bill_to_income, 2),
            "leakage_ml_day": round(leakage, 2),
            "gearing_pct": round(gearing, 2),
            "service_score": round(service_score, 1),
            "environment_score": round(environment_score, 1),
            "finance_score": round(finance_score, 1),
            "customer_score": round(customer_score, 1),
            "deferred_interventions": len(deferred),
        }
        requirement_results = _requirement_results(metrics)
        statutory_breaches = sum(1 for item in requirement_results if item["kind"] == "statutory" and item["status"] == "breached")
        metrics["statutory_breaches"] = statutory_breaches
        compliance_score = max(0, 100 - statutory_breaches * 30 - sum(1 for item in requirement_results if item["status"] == "at-risk") * 8)
        weights = req.value_weights
        weight_total = max(1, weights.service + weights.customer + weights.environment + weights.finance + weights.compliance)
        value_score = round((
            weights.service * service_score + weights.customer * customer_score +
            weights.environment * environment_score + weights.finance * finance_score +
            weights.compliance * compliance_score
        ) / weight_total, 1)

        cumulative_capex += annual_capex
        cumulative_opex += annual_opex
        cumulative_failures += len(failures)
        cumulative_deferred += len(deferred)
        decision_log.extend({"year": year, **item, "status": "completed"} for item in completed)
        decision_log.extend({"year": year, **item, "status": "deferred"} for item in deferred)

        timeline.append({
            "step": step, "year": year, "events": [event.event_type for event in year_events],
            "completed_interventions": completed, "deferred_interventions": deferred, "failures": failures,
            "capex_m": round(annual_capex, 2), "opex_m": round(annual_opex, 2), "unplanned_opex_m": round(unplanned_opex, 2),
            "revenue_m": round(revenue, 2), "debt_m": round(debt, 2), "distribution_input_ml_day": round(distribution_input, 2),
            "metrics": metrics, "requirements": requirement_results, "compliance_score": round(compliance_score, 1),
            "value_score": value_score, "source_type": "calculated",
        })

    final = timeline[-1]
    objectives = challenge["objectives"] if challenge else []
    objective_results = []
    for objective in objectives:
        value = final["metrics"][objective["metric"]]
        objective_results.append({**objective, "value": value, "passed": _metric_pass(value, objective["operator"], objective["target"])})
    challenge_score = round(sum(item["passed"] for item in objective_results) / len(objective_results) * 100, 1) if objective_results else None

    ranked_assets = sorted(assets, key=lambda asset: asset["failure_probability"] * asset["consequence_cost_m"], reverse=True)
    return {
        "scenario": {"name": req.name, "mode": req.mode, "challenge_id": req.challenge_id, "seed": req.random_seed, "start_year": req.start_year, "horizon_years": req.horizon_years},
        "summary": {
            "final_value_score": final["value_score"], "final_service_score": final["metrics"]["service_score"],
            "final_customer_score": final["metrics"]["customer_score"],
            "final_environment_score": final["metrics"]["environment_score"], "final_finance_score": final["metrics"]["finance_score"],
            "final_compliance_score": final["compliance_score"], "statutory_breaches": final["metrics"]["statutory_breaches"],
            "total_failures": cumulative_failures, "total_capex_m": round(cumulative_capex, 2), "total_opex_m": round(cumulative_opex, 2),
            "final_debt_m": final["debt_m"], "final_gearing_pct": final["metrics"]["gearing_pct"],
            "final_bill_to_income_pct": final["metrics"]["bill_to_income_pct"], "final_leakage_ml_day": final["metrics"]["leakage_ml_day"],
            "deferred_interventions": cumulative_deferred, "challenge_score": challenge_score, "source_type": "calculated",
        },
        "objective_results": objective_results,
        "timeline": timeline,
        "event_log": event_log,
        "decision_log": decision_log,
        "final_assets": [_asset_public(asset) for asset in ranked_assets],
        "requirements_catalog": REQUIREMENTS,
        "model_limitations": MODEL_LIMITATIONS,
        "source_labels": {"real": "External contextual feed only", "simulated": "Fictional company and asset data", "calculated": "Model-derived outputs"},
    }


def compare(requests: list[SimulationRequest]) -> dict:
    results = [simulate(request) for request in requests]
    metrics = [
        "final_value_score", "final_service_score", "final_customer_score", "final_environment_score", "final_finance_score",
        "final_compliance_score", "total_failures", "total_capex_m", "total_opex_m", "final_gearing_pct",
        "final_bill_to_income_pct", "statutory_breaches", "deferred_interventions",
    ]
    table = [{"name": result["scenario"]["name"], **{metric: result["summary"][metric] for metric in metrics}} for result in results]
    winner = max(table, key=lambda row: row["final_value_score"])
    return {
        "items": table,
        "winner": winner["name"],
        "basis": "Highest final synthetic value score; inspect trade-offs rather than treating this as an optimum.",
        "model_limitations": MODEL_LIMITATIONS,
    }

