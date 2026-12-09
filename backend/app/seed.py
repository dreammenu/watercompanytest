import math
import random


COMPANY = {
    "id": "sww",
    "name": "South Weald Water",
    "area": "Fictional Kent and East Sussex demonstration area",
    "base_year": 2026,
    "population": 1_265_000,
    "households": 505_000,
    "source_type": "simulated",
    "model_status": "Synthetic decision simulator; not a calibrated operational digital twin.",
}

ASSET_TYPES = {
    "reservoir": {"label": "Reservoir", "count": 5, "life": 100, "cost": 95.0, "criticality": 5, "system": "water"},
    "water_treatment": {"label": "Water treatment works", "count": 8, "life": 60, "cost": 48.0, "criticality": 5, "system": "water"},
    "wastewater_treatment": {"label": "Wastewater treatment works", "count": 10, "life": 55, "cost": 42.0, "criticality": 5, "system": "wastewater"},
    "water_pumping": {"label": "Water pumping station", "count": 18, "life": 35, "cost": 4.8, "criticality": 4, "system": "water"},
    "wastewater_pumping": {"label": "Wastewater pumping station", "count": 20, "life": 30, "cost": 3.9, "criticality": 4, "system": "wastewater"},
    "service_reservoir": {"label": "Service reservoir", "count": 12, "life": 70, "cost": 12.5, "criticality": 4, "system": "water"},
    "water_main": {"label": "Water main segment", "count": 28, "life": 80, "cost": 1.25, "criticality": 3, "system": "water"},
    "sewer": {"label": "Sewer segment", "count": 28, "life": 90, "cost": 1.45, "criticality": 3, "system": "wastewater"},
    "storm_overflow": {"label": "Storm overflow", "count": 12, "life": 45, "cost": 2.2, "criticality": 5, "system": "wastewater"},
}

PLACES = [
    "Ashford", "Battle", "Bexhill", "Canterbury", "Cranbrook", "Crowborough", "Dover",
    "Eastbourne", "Faversham", "Folkestone", "Hastings", "Maidstone", "Rye", "Sevenoaks",
    "Sittingbourne", "Tenterden", "Tonbridge", "Tunbridge Wells", "Uckfield", "Whitstable",
]


def base_probability(age: float, life: float, condition: float) -> float:
    logistic = 1 / (1 + math.exp(-5.0 * (age / life - 0.72)))
    return min(0.55, 0.002 + 0.12 * logistic + 0.06 * max(0, condition - 1) / 4)


def make_assets() -> list[dict]:
    rng = random.Random(55001)
    assets: list[dict] = []
    index = 1
    for asset_type, spec in ASSET_TYPES.items():
        for _ in range(spec["count"]):
            design_life = spec["life"] * rng.uniform(0.88, 1.12)
            age = rng.randint(2, int(design_life * 1.05))
            condition = min(5.0, max(1.0, 1 + 4 * (age / design_life) ** 1.5 + rng.uniform(-0.55, 0.45)))
            replacement = spec["cost"] * rng.uniform(0.82, 1.22)
            consequence = replacement * (0.22 + spec["criticality"] * 0.18) * rng.uniform(0.85, 1.2)
            pof = base_probability(age, design_life, condition)
            estimated_condition = min(5.0, max(1.0, condition + rng.uniform(-0.65, 0.65)))
            assets.append({
                "id": f"SWW-{index:04d}",
                "name": f"{PLACES[index % len(PLACES)]} {spec['label']} {index:02d}",
                "asset_type": asset_type,
                "asset_type_label": spec["label"],
                "system": spec["system"],
                "age_years": age,
                "design_life_years": round(design_life, 1),
                "condition": round(condition, 2),
                "estimated_condition": round(estimated_condition, 2),
                "criticality": spec["criticality"],
                "replacement_cost_m": round(replacement, 3),
                "base_opex_m": round(replacement * rng.uniform(0.012, 0.045), 3),
                "consequence_cost_m": round(consequence, 3),
                "failure_probability": round(pof, 4),
                "uncertainty": round(rng.uniform(0.08, 0.32), 2),
                "x": round(rng.uniform(-0.08, 1.35), 5),
                "y": round(rng.uniform(50.79, 51.42), 5),
                "source_type": "simulated",
            })
            index += 1
    return assets


ASSETS = make_assets()

BASELINE = {
    "revenue_m": 782.0,
    "operating_cost_m": 438.0,
    "debt_m": 2180.0,
    "regulatory_capital_value_m": 3540.0,
    "cash_interest_m": 94.8,
    "population": 1_265_000,
    "per_capita_consumption_lpd": 139.0,
    "leakage_ml_day": 82.0,
    "average_bill_gbp": 512.0,
    "median_disposable_income_gbp": 28_100.0,
    "source_type": "simulated",
}

REQUIREMENTS = [
    {"id": "STAT-01", "kind": "statutory", "name": "Safe drinking water", "metric": "water_quality_events", "threshold": 2, "direction": "max", "adjustable": False, "description": "Illustrative non-adjustable proxy for drinking-water duties; legal applicability requires specialist verification."},
    {"id": "STAT-02", "kind": "statutory", "name": "Environmental permit protection", "metric": "pollution_incidents", "threshold": 6, "direction": "max", "adjustable": False, "description": "Illustrative non-adjustable discharge and pollution-control proxy."},
    {"id": "STAT-03", "kind": "statutory", "name": "Supply continuity", "metric": "interruptions_minutes", "threshold": 18, "direction": "max", "adjustable": False, "description": "Illustrative service-continuity proxy, not a current company performance commitment."},
    {"id": "POL-01", "kind": "policy", "name": "Risk-based renewals", "metric": "high_risk_assets", "threshold": 25, "direction": "max", "adjustable": True, "description": "Adjustable operating policy for prioritising high-risk assets."},
    {"id": "POL-02", "kind": "policy", "name": "Affordability guardrail", "metric": "bill_to_income_pct", "threshold": 2.5, "direction": "max", "adjustable": True, "description": "Adjustable synthetic policy guardrail for customer affordability."},
    {"id": "POL-03", "kind": "policy", "name": "Leakage improvement", "metric": "leakage_ml_day", "threshold": 75, "direction": "max", "adjustable": True, "description": "Adjustable internal leakage ambition."},
]

EVENT_CATALOG = [
    {"id": "drought", "name": "Multi-season drought", "effect": "Raises demand, supply stress and water-asset deterioration."},
    {"id": "flood", "name": "Severe rainfall and flooding", "effect": "Raises wastewater load, pollution risk and repair costs."},
    {"id": "energy_shock", "name": "Energy price shock", "effect": "Raises operating expenditure, especially treatment and pumping."},
    {"id": "major_failure", "name": "Critical asset failure", "effect": "Forces one critical asset failure in the selected year."},
    {"id": "financial_shock", "name": "Financing shock", "effect": "Raises interest and constrains financial headroom."},
]

CHALLENGES = [
    {
        "id": "drought-2030",
        "name": "Drought 2030",
        "brief": "Maintain supply and affordability through a severe drought while protecting statutory proxies.",
        "horizon_years": 6,
        "events": [{"event_type": "drought", "year": 3, "severity": 1.4}],
        "objectives": [
            {"metric": "interruptions_minutes", "operator": "<=", "target": 18, "label": "Supply interruptions ≤ 18 minutes"},
            {"metric": "bill_to_income_pct", "operator": "<=", "target": 2.5, "label": "Bill-to-income ≤ 2.5%"},
            {"metric": "statutory_breaches", "operator": "<=", "target": 0, "label": "No statutory proxy breaches in final year"},
        ],
    },
    {
        "id": "river-recovery",
        "name": "River Recovery",
        "brief": "Reduce pollution and wastewater failures during a flood-prone regulatory period.",
        "horizon_years": 8,
        "events": [{"event_type": "flood", "year": 2, "severity": 1.25}, {"event_type": "flood", "year": 6, "severity": 1.5}],
        "objectives": [
            {"metric": "pollution_incidents", "operator": "<=", "target": 5, "label": "Pollution incidents ≤ 5"},
            {"metric": "wastewater_failures", "operator": "<=", "target": 3, "label": "Wastewater failures ≤ 3"},
            {"metric": "environment_score", "operator": ">=", "target": 75, "label": "Environment score ≥ 75"},
        ],
    },
    {
        "id": "finance-squeeze",
        "name": "Finance Squeeze",
        "brief": "Protect service and compliance while capital and financing pressures intensify.",
        "horizon_years": 7,
        "events": [{"event_type": "energy_shock", "year": 2, "severity": 1.3}, {"event_type": "financial_shock", "year": 4, "severity": 1.4}],
        "objectives": [
            {"metric": "gearing_pct", "operator": "<=", "target": 75, "label": "Gearing ≤ 75%"},
            {"metric": "service_score", "operator": ">=", "target": 70, "label": "Service score ≥ 70"},
            {"metric": "deferred_interventions", "operator": "<=", "target": 4, "label": "Deferred interventions ≤ 4"},
        ],
    },
]

MODEL_LIMITATIONS = [
    "All company, customer, asset and finance data are fictional and simulated.",
    "Random failures are reproducible from the scenario seed, not calibrated to a real utility.",
    "Requirements are learning proxies and do not establish legal compliance.",
    "Real Environment Agency feeds, when available, provide context only and do not calibrate asset state.",
    "Results support learning and option comparison, not operational, regulatory or investment decisions.",
]

