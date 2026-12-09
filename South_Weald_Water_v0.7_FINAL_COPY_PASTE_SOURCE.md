# South Weald Water v0.7 — FINAL tested github.dev source

**Target branch: `develop`**. Keep `main` unchanged until CI and the Vercel branch preview pass.

Each heading is the exact repository-relative path. Replace the full contents of that file with the block below it.

## `.github/workflows/ci.yml`

````yaml
name: CI
on:
  push:
    branches: [develop]
  pull_request:
    branches: [main]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - uses: actions/setup-node@v4
        with:
          node-version: '22'
      - run: pip install -r backend/requirements.txt
      - run: PYTHONPATH=backend pytest -q backend/tests
      - run: node --check public/app.js
      - run: python -c "from api.index import app; assert app.version == '0.7.0'"

````

## `.gitignore`

````text
__pycache__/
*.py[cod]
.pytest_cache/
.venv/
node_modules/
.vercel/
.env
.env.*
*.sqlite3
*.csv

````

## `README.md`

````markdown
# South Weald Water — Connected Asset Simulator v0.7

A game-like learning environment for exploring how a fictional integrated water and wastewater company creates value through asset-management decisions.

## What v0.7 adds

- 141 connected, ageing simulated assets across water and wastewater systems.
- Estimated condition, uncertainty and inspection-led revelation of synthetic true condition.
- Reproducible stochastic failures using a user-visible random seed.
- Inspection, maintenance, refurbishment and replacement decisions with priority and timing.
- Annual CAPEX, maintenance and compliance budgets with constrained allocation and deferred work.
- Guided drought, river-recovery and finance challenges plus an unrestricted open sandbox.
- Drought, flood, energy, critical-failure and financial shocks.
- Emergency response strategies with cost and service trade-offs.
- Five-dimension value framework: service, customer, environment, finance and compliance.
- Non-adjustable statutory learning proxies separated from adjustable operating policies.
- Annual operations log, requirements status, end-of-run debrief, local scenario saving, comparison and CSV export.
- IAM/ISO line-of-sight learning explanations.

## Important model boundary

This is a **synthetic decision simulator**, not a calibrated operational digital twin. Company, asset, finance and customer data are fictional. Requirements are learning proxies and do not establish legal compliance. A real Environment Agency station feed is contextual only and does not calibrate asset state.

## Privacy

The application does not ask for or store names, email addresses or identifiable player records. Scenario comparison is stored only in the current browser's local storage. No colleague source code or player records are included.

## Safe manual GitHub workflow

Keep `main` unchanged until v0.7 passes review:

1. Open `https://github.dev/dreammenu/watercompanytest`.
2. Open the Source Control branch menu.
3. Create and switch to branch `develop` from the current `main`.
4. Create or replace the files listed in `MANUAL_COPY_MANIFEST.md` using the supplied v0.7 source.
5. Commit to `develop` with message `Build connected asset simulator v0.7`.
6. In GitHub, open a pull request from `develop` to `main` but **do not merge yet**.
7. Use Vercel's branch preview for `develop` and complete the verification checklist below.
8. Merge only after the preview passes.

## Local run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload
```

Open `http://localhost:8000`.

## Tests

```bash
PYTHONPATH=backend pytest -q backend/tests
node --check public/app.js
python -c "from api.index import app; assert app.version == '0.7.0'"
```

## Preview verification

- `/` loads the polished game interface.
- `/api/health` reports version `0.7.0`.
- `/api/assets` reports 141 assets and does not expose initial true condition.
- Guided mode can run `Drought 2030` and produces three objective results.
- Sandbox policies, weights, events and interventions affect the timeline.
- Inspection marks an asset's condition as revealed in the debrief.
- Low budgets defer unaffordable replacements.
- Re-running the same seed produces the same results.
- At least two saved scenarios can be compared.
- Timeline CSV export downloads without sending personal data.

````

## `MANUAL_COPY_MANIFEST.md`

````markdown
# Manual copy manifest

Copy these files to the `develop` branch in github.dev. Paths are relative to the repository root.

1. `.github/workflows/ci.yml`
2. `.gitignore`
3. `README.md`
4. `requirements.txt`
5. `vercel.json`
6. `api/index.py`
7. `backend/app/__init__.py`
8. `backend/app/models.py`
9. `backend/app/seed.py`
10. `backend/app/simulator.py`
11. `backend/app/main.py`
12. `backend/requirements.txt`
13. `backend/tests/test_api.py`
14. `public/index.html`
15. `public/app.js`
16. `public/styles.css`

Do not copy the Asset Horizon benchmark zip, its database, player CSV, bytecode, launcher scripts or source files into this repository.

````

## `requirements.txt`

````text
fastapi==0.115.6
httpx==0.28.1
pydantic==2.10.4

````

## `vercel.json`

````json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "version": 2,
  "builds": [
    { "src": "api/index.py", "use": "@vercel/python" },
    { "src": "public/**", "use": "@vercel/static" }
  ],
  "routes": [
    { "src": "/api/(.*)", "dest": "api/index.py" },
    { "src": "/(.*\\.(?:css|js|png|jpg|jpeg|gif|svg|ico|webp|woff|woff2))", "dest": "/public/$1" },
    { "src": "/", "dest": "/public/index.html" },
    { "src": "/(.*)", "dest": "/public/index.html" }
  ]
}

````

## `api/index.py`

````python
"""Vercel ASGI entry point for South Weald Water v0.7."""
from backend.app.main import app

__all__ = ["app"]

````

## `backend/app/__init__.py`

````python

````

## `backend/app/models.py`

````python
from typing import Literal

from pydantic import BaseModel, Field


ActionType = Literal["inspect", "maintain", "refurbish", "replace"]
EventType = Literal["drought", "flood", "energy_shock", "major_failure", "financial_shock"]
GameMode = Literal["guided", "sandbox"]


class Intervention(BaseModel):
    asset_id: str
    action: ActionType
    year: int = Field(default=1, ge=1, le=25)
    priority: int = Field(default=3, ge=1, le=5)


class EventSelection(BaseModel):
    event_type: EventType
    year: int = Field(default=1, ge=1, le=25)
    severity: float = Field(default=1.0, ge=0.25, le=2.0)


class Policies(BaseModel):
    annual_capex_budget_m: float = Field(default=85.0, ge=0, le=500)
    annual_maintenance_budget_m: float = Field(default=34.0, ge=0, le=250)
    compliance_budget_m: float = Field(default=12.0, ge=0, le=100)
    resilience_budget_pct: float = Field(default=12.0, ge=0, le=50)
    inspection_coverage_pct: float = Field(default=20.0, ge=0, le=100)
    leakage_reduction_pct_pa: float = Field(default=1.2, ge=0, le=10)
    demand_management_pct: float = Field(default=5.0, ge=0, le=30)
    environmental_priority_pct: float = Field(default=35.0, ge=0, le=100)
    tariff_change_pct_pa: float = Field(default=0.0, ge=-10, le=20)
    failure_response: Literal["emergency_repair", "isolate_and_reroute", "defer_noncritical"] = "isolate_and_reroute"


class ValueWeights(BaseModel):
    service: float = Field(default=25, ge=0, le=100)
    customer: float = Field(default=20, ge=0, le=100)
    environment: float = Field(default=20, ge=0, le=100)
    finance: float = Field(default=15, ge=0, le=100)
    compliance: float = Field(default=20, ge=0, le=100)


class SimulationRequest(BaseModel):
    name: str = Field(default="Working scenario", min_length=1, max_length=80)
    mode: GameMode = "sandbox"
    challenge_id: str | None = None
    start_year: int = Field(default=2026, ge=2026, le=2050)
    horizon_years: int = Field(default=10, ge=1, le=25)
    random_seed: int = Field(default=55001, ge=0, le=2_147_483_647)
    policies: Policies = Field(default_factory=Policies)
    value_weights: ValueWeights = Field(default_factory=ValueWeights)
    interventions: list[Intervention] = Field(default_factory=list)
    events: list[EventSelection] = Field(default_factory=list)


class ComparisonRequest(BaseModel):
    scenarios: list[SimulationRequest] = Field(min_length=2, max_length=4)

````

## `backend/app/seed.py`

````python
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

````

## `backend/app/simulator.py`

````python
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

````

## `backend/app/main.py`

````python
from datetime import datetime, timezone
from pathlib import Path

import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from .models import ComparisonRequest, SimulationRequest
from .seed import ASSETS, CHALLENGES, COMPANY, EVENT_CATALOG, MODEL_LIMITATIONS, REQUIREMENTS
from .simulator import compare, simulate


app = FastAPI(
    title="South Weald Water Simulator API",
    version="0.7.0",
    description="Synthetic water-company asset-management learning simulator; not a calibrated operational digital twin.",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "version": "0.7.0",
        "time": datetime.now(timezone.utc).isoformat(),
        "model_status": COMPANY["model_status"],
    }


@app.get("/api/config")
def config():
    return {
        "company": COMPANY,
        "challenges": CHALLENGES,
        "events": EVENT_CATALOG,
        "requirements": REQUIREMENTS,
        "model_limitations": MODEL_LIMITATIONS,
        "asset_count": len(ASSETS),
    }


@app.get("/api/assets")
def assets(
    asset_type: str | None = None,
    system: str | None = None,
    limit: int = Query(default=141, ge=1, le=141),
):
    raw_rows = [
        asset for asset in ASSETS
        if (not asset_type or asset["asset_type"] == asset_type)
        and (not system or asset["system"] == system)
    ][:limit]
    rows = [
        {
            **{key: value for key, value in item.items() if key != "condition"},
            "condition_revealed": False,
            "condition_note": "Estimated condition includes synthetic uncertainty; inspect to reveal true condition in the debrief.",
        }
        for item in raw_rows
    ]
    return {"items": rows, "count": len(rows), "total": len(ASSETS), "source_type": "simulated"}


@app.get("/api/assets/{asset_id}")
def asset(asset_id: str):
    found = next((item for item in ASSETS if item["id"] == asset_id), None)
    if not found:
        raise HTTPException(status_code=404, detail="Asset not found")
    return found


@app.post("/api/simulate")
def run_simulation(request: SimulationRequest):
    try:
        return simulate(request)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/api/compare")
def compare_scenarios(request: ComparisonRequest):
    try:
        return compare(request.scenarios)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.get("/api/environment/stations")
async def environment_stations(
    lat: float = Query(51.05),
    long: float = Query(0.62),
    dist: int = Query(70, ge=1, le=100),
):
    url = "https://environment.data.gov.uk/flood-monitoring/id/stations"
    try:
        async with httpx.AsyncClient(timeout=9, headers={"User-Agent": "South-Weald-Water-Simulator/0.7"}) as client:
            response = await client.get(url, params={"lat": lat, "long": long, "dist": dist})
            response.raise_for_status()
            raw = response.json().get("items", [])
        items = [
            {
                "stationReference": item.get("stationReference"),
                "label": item.get("label"),
                "lat": item.get("lat"),
                "long": item.get("long"),
                "riverName": item.get("riverName"),
                "town": item.get("town"),
                "source_type": "real",
            }
            for item in raw if item.get("lat") is not None and item.get("long") is not None
        ][:100]
        return {"items": items, "count": len(items), "live": True, "source_type": "real", "usage": "Context only; not used to calibrate the simulation."}
    except Exception as exc:
        return {
            "items": [], "count": 0, "live": False, "source_type": "real",
            "warning": "Environment Agency feed unavailable. Simulation remains synthetic and independent.",
            "detail": str(exc)[:140], "usage": "Context only; not used to calibrate the simulation.",
        }


static_dir = Path(__file__).resolve().parents[2] / "public"
if static_dir.exists():
    @app.get("/{full_path:path}")
    def spa(full_path: str):
        target = static_dir / full_path
        if target.is_file():
            return FileResponse(target)
        return FileResponse(static_dir / "index.html")

````

## `backend/requirements.txt`

````text
fastapi==0.115.6
uvicorn[standard]==0.34.0
httpx==0.28.1
pydantic==2.10.4
pytest==8.3.4

````

## `backend/tests/test_api.py`

````python
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def sandbox_payload(name="A", seed=42):
    return {
        "name": name,
        "mode": "sandbox",
        "horizon_years": 5,
        "random_seed": seed,
        "policies": {
            "annual_capex_budget_m": 80,
            "annual_maintenance_budget_m": 30,
            "compliance_budget_m": 12,
            "resilience_budget_pct": 10,
            "inspection_coverage_pct": 20,
            "leakage_reduction_pct_pa": 1.2,
            "demand_management_pct": 5,
            "environmental_priority_pct": 35,
            "tariff_change_pct_pa": 0,
            "failure_response": "isolate_and_reroute",
        },
        "value_weights": {"service": 25, "customer": 20, "environment": 20, "finance": 15, "compliance": 20},
        "interventions": [{"asset_id": "SWW-0001", "action": "inspect", "year": 1, "priority": 5}, {"asset_id": "SWW-0002", "action": "replace", "year": 2, "priority": 4}],
        "events": [{"event_type": "drought", "year": 3, "severity": 1.2}],
    }


def test_health_config_and_assets():
    assert client.get("/").status_code == 200
    health = client.get("/api/health").json()
    assert health["version"] == "0.7.0"
    config = client.get("/api/config").json()
    assert config["asset_count"] == 141
    assert len(config["challenges"]) == 3
    assets = client.get("/api/assets").json()
    assert assets["count"] == 141
    assert "condition" not in assets["items"][0]
    assert "estimated_condition" in assets["items"][0]


def test_sandbox_is_deterministic_and_connected():
    first = client.post("/api/simulate", json=sandbox_payload()).json()
    second = client.post("/api/simulate", json=sandbox_payload()).json()
    assert first["summary"] == second["summary"]
    assert len(first["timeline"]) == 5
    assert len(first["final_assets"]) == 141
    assert first["timeline"][2]["events"] == ["drought"]
    assert first["summary"]["total_capex_m"] <= 5 * 80
    assert all("requirements" in year for year in first["timeline"])
    inspected = next(item for item in first["final_assets"] if item["id"] == "SWW-0001")
    assert inspected["condition_revealed"] is True


def test_budget_constraint_defers_work():
    payload = sandbox_payload()
    payload["policies"]["annual_capex_budget_m"] = 1
    payload["interventions"] = [{"asset_id": "SWW-0001", "action": "replace", "year": 1, "priority": 5}]
    result = client.post("/api/simulate", json=payload)
    assert result.status_code == 200
    assert result.json()["summary"]["deferred_interventions"] >= 1


def test_guided_mode_and_objectives():
    payload = sandbox_payload("Drought guided")
    payload.update({"mode": "guided", "challenge_id": "drought-2030", "horizon_years": 6})
    payload["events"] = []
    result = client.post("/api/simulate", json=payload)
    assert result.status_code == 200
    body = result.json()
    assert len(body["objective_results"]) == 3
    assert "drought" in body["timeline"][2]["events"]
    assert body["summary"]["challenge_score"] is not None


def test_scenario_comparison():
    a = sandbox_payload("Maintain", 1)
    b = sandbox_payload("Replace", 2)
    b["interventions"] = [{"asset_id": "SWW-0001", "action": "replace", "year": 1, "priority": 5}]
    result = client.post("/api/compare", json={"scenarios": [a, b]})
    assert result.status_code == 200
    body = result.json()
    assert len(body["items"]) == 2
    assert body["winner"] in {"Maintain", "Replace"}

````

## `public/index.html`

````html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="description" content="South Weald Water synthetic asset-management learning simulator">
  <title>South Weald Water · Simulator v0.7</title>
  <link rel="stylesheet" href="/styles.css">
</head>
<body>
  <header class="topbar">
    <button class="brand" data-view="home" aria-label="South Weald Water home">
      <span class="brand-mark">S</span><span><b>South Weald Water</b><small>Connected asset simulator · v0.7</small></span>
    </button>
    <nav id="nav">
      <button data-view="home" class="active">Start</button>
      <button data-view="portfolio">World</button>
      <button data-view="plan">Plan</button>
      <button data-view="results">Timeline</button>
      <button data-view="compare">Compare</button>
      <button data-view="learn">Learn</button>
    </nav>
    <span class="model-badge"><i></i>Synthetic model</span>
  </header>

  <main>
    <section id="home" class="view active">
      <div class="hero">
        <div>
          <p class="eyebrow">Asset management as a playable system</p>
          <h1>Run the company. Make the trade-offs. See the consequences.</h1>
          <p>Manage a fictional integrated water and wastewater company across ageing assets, uncertain information, constrained budgets, shocks, customer outcomes and non-adjustable statutory proxies.</p>
          <div class="hero-actions">
            <button class="primary" id="guidedStart">Choose a guided challenge</button>
            <button class="secondary inverse" id="sandboxStart">Open sandbox</button>
          </div>
          <p class="disclaimer">Learning simulator only — not a calibrated operational digital twin, compliance assessment or investment recommendation.</p>
        </div>
        <div class="hero-score">
          <span>Connected world</span><strong>141</strong><small>simulated assets</small>
          <div class="mini-grid"><span>Water</span><span>Wastewater</span><span>Customers</span><span>Finance</span></div>
        </div>
      </div>

      <div class="section-head"><div><p class="eyebrow">Two ways to play</p><h2>Guidance when you want it. Freedom when you do not.</h2></div></div>
      <div class="mode-grid">
        <article class="mode-card guided"><span class="mode-icon">◎</span><h3>Guided challenges</h3><p>Take on drought, river recovery and financial-pressure missions with objectives, scripted shocks, learning prompts and a debrief.</p><button class="secondary" id="guidedCard">View challenges</button></article>
        <article class="mode-card sandbox"><span class="mode-icon">∞</span><h3>Open sandbox</h3><p>Set value weights, policies, budgets, event timing and asset interventions. Save alternatives and compare consequences.</p><button class="secondary" id="sandboxCard">Configure sandbox</button></article>
      </div>

      <div id="challengePanel" class="panel hidden">
        <div class="section-head"><div><p class="eyebrow">Guided mode</p><h2>Select a board-level challenge</h2></div><button class="text-button" id="closeChallenges">Close</button></div>
        <div id="challengeCards" class="challenge-grid"></div>
      </div>

      <div class="provenance-strip">
        <span><i class="dot simulated"></i><b>Simulated</b> fictional company and asset data</span>
        <span><i class="dot calculated"></i><b>Calculated</b> model-derived consequences</span>
        <span><i class="dot real"></i><b>Real</b> contextual feed, never used as calibration</span>
      </div>
    </section>

    <section id="portfolio" class="view">
      <div class="page-head"><div><p class="eyebrow">The connected world</p><h1>Asset portfolio</h1><p>Estimated condition is visible. True synthetic condition is revealed by inspection and in the end-of-run debrief.</p></div><div class="filters"><select id="systemFilter"><option value="">All systems</option><option value="water">Water</option><option value="wastewater">Wastewater</option></select><input id="assetSearch" placeholder="Search assets" aria-label="Search assets"></div></div>
      <div class="world-grid">
        <article class="map-card"><div class="map-key"><span><i class="asset-dot good"></i>lower estimated risk</span><span><i class="asset-dot watch"></i>watch</span><span><i class="asset-dot poor"></i>high</span></div><div id="assetMap" class="asset-map" aria-label="Simulated asset map"></div></article>
        <aside id="assetDetail" class="asset-detail"><div class="empty-state"><b>Select an asset</b><p>Choose a map point or portfolio row.</p></div></aside>
      </div>
      <article class="table-card"><div class="table-head"><b id="assetCount">Assets</b><span>Ranked using estimated risk; uncertainty matters.</span></div><div class="asset-table-wrap"><table><thead><tr><th>Asset</th><th>System</th><th>Est. condition</th><th>Uncertainty</th><th>Annual failure</th><th>Est. risk</th><th></th></tr></thead><tbody id="assetRows"></tbody></table></div></article>
    </section>

    <section id="plan" class="view">
      <div class="page-head"><div><p class="eyebrow" id="modeLabel">Open sandbox</p><h1>Strategy room</h1><p id="modeBrief">Configure a future, then commit the plan and observe the consequences.</p></div><div class="run-box"><label>Scenario name<input id="scenarioName" value="Strategy A" maxlength="80"></label><button class="primary" id="runSimulation">Run scenario</button></div></div>
      <div id="objectivePanel" class="objective-panel hidden"></div>
      <div class="strategy-layout">
        <div>
          <article class="panel"><div class="panel-title"><div><p class="eyebrow">Value framework</p><h2>What does good look like?</h2></div><span id="weightTotal" class="pill">100%</span></div><p class="helper">Weights shape the synthetic value score; they do not change statutory proxy thresholds.</p><div id="weightControls" class="weight-grid"></div></article>
          <article class="panel"><div class="panel-title"><div><p class="eyebrow">Adjustable policy</p><h2>Budgets and operating choices</h2></div><span class="tag policy">adjustable</span></div><div id="policyControls" class="control-grid"></div></article>
          <article class="panel"><div class="panel-title"><div><p class="eyebrow">Uncertainty and shocks</p><h2>Event deck</h2></div><button class="text-button" id="addEvent">Add event</button></div><div id="eventList"></div></article>
        </div>
        <aside>
          <article class="panel sticky"><div class="panel-title"><div><p class="eyebrow">Investment programme</p><h2>Planned interventions</h2></div><span id="planCount" class="pill">0</span></div><div id="interventionList"><p class="empty-row">Add an asset from the World view.</p></div><button class="secondary wide" data-view="portfolio">Find assets</button></article>
          <article class="panel statutory"><div class="panel-title"><div><p class="eyebrow">Non-adjustable proxies</p><h2>Statutory guardrails</h2></div><span class="tag locked">locked</span></div><div id="statutoryList"></div></article>
        </aside>
      </div>
    </section>

    <section id="results" class="view">
      <div id="noResults" class="empty-page"><span>↗</span><h1>No scenario results yet</h1><p>Configure a guided challenge or open sandbox strategy, then run the simulation.</p><button class="primary" data-view="plan">Open strategy room</button></div>
      <div id="resultsBody" class="hidden">
        <div class="page-head"><div><p class="eyebrow">Operations log and debrief</p><h1 id="resultTitle">Scenario result</h1><p>Move through annual rounds to inspect decisions, shocks, failures and measurable consequences.</p></div><div class="result-actions"><button class="secondary" id="saveScenario">Save for comparison</button><button class="secondary" id="exportCsv">Export timeline CSV</button></div></div>
        <div id="scoreCards" class="score-cards"></div>
        <article class="timeline-card"><div class="timeline-top"><button id="prevYear" class="round">←</button><div><span>Annual round</span><strong id="timelineYear">—</strong></div><input id="timelineSlider" type="range" min="0" max="0" value="0"><button id="nextYear" class="round">→</button></div><div id="yearDetail" class="year-detail"></div></article>
        <div class="results-grid"><article class="panel"><div class="panel-title"><h2>Value trajectory</h2><span class="tag calculated">calculated</span></div><div id="trajectory"></div></article><article class="panel"><div class="panel-title"><h2>Requirements status</h2><span class="tag locked">statutory separated</span></div><div id="requirementResults"></div></article></div>
        <div class="results-grid"><article class="panel"><h2>Highest residual asset risks</h2><div id="finalAssets"></div></article><article class="panel"><h2>Guided objectives and debrief</h2><div id="debrief"></div></article></div>
      </div>
    </section>

    <section id="compare" class="view">
      <div class="page-head"><div><p class="eyebrow">Alternative futures</p><h1>Scenario comparison</h1><p>Compare trade-offs across up to four locally saved strategies. No player identity is collected or sent.</p></div><button class="secondary" id="clearSaved">Clear saved scenarios</button></div>
      <div id="savedScenarios" class="saved-grid"></div>
      <div id="comparisonResult" class="panel"><div class="empty-state"><b>Save at least two scenarios</b><p>Run a scenario, save it, adjust the plan and run again.</p></div></div>
    </section>

    <section id="learn" class="view">
      <div class="page-head"><div><p class="eyebrow">IAM and ISO line of sight</p><h1>Why the game behaves this way</h1><p>Learning explanations connect organisational value to decisions, lifecycle delivery, information, risk and outcomes.</p></div></div>
      <div class="learning-grid"><article class="panel"><h2>Line of sight</h2><ol class="line-sight"><li><b>Stakeholder value</b><span>Service, customers, environment, finance and compliance.</span></li><li><b>Objectives and guardrails</b><span>Adjustable policies operate inside non-adjustable statutory proxies.</span></li><li><b>Information and uncertainty</b><span>Estimated condition improves through inspection.</span></li><li><b>Lifecycle decisions</b><span>Maintain, refurbish, replace or accept/defer risk.</span></li><li><b>Measured consequences</b><span>Failures, expenditure, bills, pollution, debt and value.</span></li></ol></article><article class="panel"><h2>Decision lessons</h2><div class="lesson"><b>Inspection is not repair</b><p>It reduces uncertainty and can change priorities, but does not remove underlying deterioration.</p></div><div class="lesson"><b>Lowest cost is not highest value</b><p>Deferred work can protect near-term cash while increasing failure, customer and environmental exposure.</p></div><div class="lesson"><b>Requirements are not all adjustable</b><p>Operating policies can be explored; statutory duties cannot be switched off by the player.</p></div><div class="lesson"><b>Optimisation needs judgement</b><p>The model makes trade-offs visible but does not produce a real-world optimal plan.</p></div></article></div>
      <article class="panel limitations"><h2>Model boundaries</h2><ul id="limitations"></ul></article>
    </section>
  </main>

  <div id="toast" role="status" aria-live="polite"></div>
  <script src="/app.js"></script>
</body>
</html>

````

## `public/app.js`

````javascript
const $ = (s) => document.querySelector(s);
const $$ = (s) => [...document.querySelectorAll(s)];
const money = (v, d = 1) => `£${Number(v || 0).toFixed(d)}m`;
const clamp = (n, a, b) => Math.max(a, Math.min(b, n));

const state = {
  config: null,
  assets: [],
  filtered: [],
  selectedAsset: null,
  request: null,
  result: null,
  timelineIndex: 0,
  saved: JSON.parse(localStorage.getItem("sww-scenarios-v07") || "[]"),
};

const weightDefinitions = [
  ["service", "Reliable service"], ["customer", "Customer value"], ["environment", "Environment"],
  ["finance", "Financial resilience"], ["compliance", "Requirements"],
];
const policyDefinitions = [
  ["annual_capex_budget_m", "Annual CAPEX budget", "£m", 0, 500, 1],
  ["annual_maintenance_budget_m", "Maintenance budget", "£m", 0, 250, 1],
  ["compliance_budget_m", "Compliance & assurance", "£m", 0, 100, 1],
  ["resilience_budget_pct", "CAPEX reserved for resilience", "%", 0, 50, 1],
  ["inspection_coverage_pct", "Annual inspection coverage", "%", 0, 100, 1],
  ["leakage_reduction_pct_pa", "Leakage reduction ambition", "% p.a.", 0, 10, 0.1],
  ["demand_management_pct", "Demand management", "%", 0, 30, 0.5],
  ["environmental_priority_pct", "Environmental allocation priority", "%", 0, 100, 1],
  ["tariff_change_pct_pa", "Real tariff change", "% p.a.", -10, 20, 0.25],
];

function defaultRequest() {
  return {
    name: "Strategy A", mode: "sandbox", challenge_id: null, start_year: 2026, horizon_years: 10,
    random_seed: 55001,
    policies: {
      annual_capex_budget_m: 85, annual_maintenance_budget_m: 34, compliance_budget_m: 12,
      resilience_budget_pct: 12, inspection_coverage_pct: 20, leakage_reduction_pct_pa: 1.2,
      demand_management_pct: 5, environmental_priority_pct: 35, tariff_change_pct_pa: 0,
      failure_response: "isolate_and_reroute",
    },
    value_weights: { service: 25, customer: 20, environment: 20, finance: 15, compliance: 20 },
    interventions: [], events: [],
  };
}

async function api(path, options = {}) {
  const response = await fetch(path, options);
  if (!response.ok) throw new Error((await response.text()).slice(0, 500));
  return response.json();
}

function toast(message, error = false) {
  const el = $("#toast");
  el.textContent = message;
  el.className = error ? "show error" : "show";
  setTimeout(() => { el.className = ""; }, 2800);
}

function show(view) {
  $$(".view").forEach((el) => el.classList.toggle("active", el.id === view));
  $$("#nav button").forEach((el) => el.classList.toggle("active", el.dataset.view === view));
  window.scrollTo({ top: 0, behavior: "smooth" });
  if (view === "portfolio") renderAssets();
  if (view === "plan") renderPlan();
  if (view === "results") renderResults();
  if (view === "compare") renderSaved();
}

function selectMode(mode, challenge = null) {
  state.request = defaultRequest();
  state.request.mode = mode;
  if (mode === "guided" && challenge) {
    state.request.challenge_id = challenge.id;
    state.request.name = challenge.name;
    state.request.horizon_years = challenge.horizon_years;
    $("#modeLabel").textContent = "Guided challenge";
    $("#modeBrief").textContent = challenge.brief;
  } else {
    $("#modeLabel").textContent = "Open sandbox";
    $("#modeBrief").textContent = "Configure a future, commit the plan and observe connected consequences.";
  }
  $("#scenarioName").value = state.request.name;
  renderPlan();
  show("plan");
}

function renderChallenges() {
  $("#challengeCards").innerHTML = state.config.challenges.map((challenge) => `
    <article class="challenge-card">
      <span class="tag guided">guided · ${challenge.horizon_years} rounds</span>
      <h3>${challenge.name}</h3><p>${challenge.brief}</p>
      <ul>${challenge.objectives.map((item) => `<li>${item.label}</li>`).join("")}</ul>
      <button class="primary choose-challenge" data-id="${challenge.id}">Play challenge</button>
    </article>`).join("");
  $$(".choose-challenge").forEach((button) => button.onclick = () => {
    selectMode("guided", state.config.challenges.find((item) => item.id === button.dataset.id));
  });
}

function estimatedRisk(asset) {
  return asset.failure_probability * asset.consequence_cost_m;
}

function riskClass(asset) {
  const risk = estimatedRisk(asset);
  return risk >= 2 ? "poor" : risk >= 0.5 ? "watch" : "good";
}

function renderAssets() {
  const term = $("#assetSearch").value.toLowerCase().trim();
  const system = $("#systemFilter").value;
  state.filtered = state.assets.filter((asset) => (!system || asset.system === system) && (!term || `${asset.name} ${asset.asset_type_label} ${asset.id}`.toLowerCase().includes(term)));
  const ranked = [...state.filtered].sort((a, b) => estimatedRisk(b) - estimatedRisk(a));
  $("#assetCount").textContent = `${ranked.length} of ${state.assets.length} assets`;
  $("#assetRows").innerHTML = ranked.map((asset) => `
    <tr data-id="${asset.id}"><td><b>${asset.name}</b><small>${asset.id} · ${asset.asset_type_label}</small></td>
    <td><span class="tag ${asset.system}">${asset.system}</span></td><td><span class="condition c${Math.ceil(asset.estimated_condition)}">${asset.estimated_condition.toFixed(1)}</span></td>
    <td>${Math.round(asset.uncertainty * 100)}%</td><td>${(asset.failure_probability * 100).toFixed(1)}%</td>
    <td>${money(estimatedRisk(asset), 2)}/y</td><td><button class="icon-button asset-open" aria-label="Open asset">→</button></td></tr>`).join("");
  $$("#assetRows tr").forEach((row) => row.onclick = () => selectAsset(row.dataset.id));
  renderMap(ranked);
}

function renderMap(assets) {
  const minX = -0.08, maxX = 1.35, minY = 50.79, maxY = 51.42;
  $("#assetMap").innerHTML = `<div class="coast"></div>${assets.map((asset) => {
    const left = 5 + (asset.x - minX) / (maxX - minX) * 90;
    const top = 94 - (asset.y - minY) / (maxY - minY) * 88;
    return `<button class="map-asset ${riskClass(asset)}" data-id="${asset.id}" style="left:${left}%;top:${top}%" title="${asset.name}"></button>`;
  }).join("")}<span class="map-label north">N</span><span class="map-label kent">KENT</span><span class="map-label sussex">EAST SUSSEX</span>`;
  $$(".map-asset").forEach((point) => point.onclick = (event) => { event.stopPropagation(); selectAsset(point.dataset.id); });
}

function selectAsset(id) {
  const asset = state.assets.find((item) => item.id === id);
  if (!asset) return;
  state.selectedAsset = asset;
  $("#assetDetail").innerHTML = `
    <span class="tag simulated">simulated</span><p class="eyebrow">${asset.asset_type_label} · ${asset.id}</p><h2>${asset.name}</h2>
    <div class="metric-grid"><div><span>Estimated condition</span><b>${asset.estimated_condition.toFixed(1)}/5</b></div>
    <div><span>Uncertainty</span><b>±${Math.round(asset.uncertainty * 100)}%</b></div><div><span>Failure probability</span><b>${(asset.failure_probability * 100).toFixed(1)}%</b></div>
    <div><span>Estimated annual risk</span><b>${money(estimatedRisk(asset), 2)}</b></div><div><span>Criticality</span><b>${asset.criticality}/5</b></div><div><span>Replacement</span><b>${money(asset.replacement_cost_m, 2)}</b></div></div>
    <div class="uncertainty-note"><b>True condition hidden</b><p>Inspection reduces uncertainty and reveals the synthetic true condition in the debrief.</p></div>
    <label>Action<select id="assetAction"><option value="inspect">Inspect</option><option value="maintain">Maintain</option><option value="refurbish" selected>Refurbish</option><option value="replace">Replace</option></select></label>
    <div class="mini-form"><label>Round<input id="assetYear" type="number" min="1" max="25" value="1"></label><label>Priority<input id="assetPriority" type="number" min="1" max="5" value="3"></label></div>
    <button class="primary wide" id="addIntervention">Add to programme</button>`;
  $("#addIntervention").onclick = () => addIntervention(asset.id, $("#assetAction").value, +$("#assetYear").value, +$("#assetPriority").value);
}

function addIntervention(assetId, action, year, priority) {
  state.request ||= defaultRequest();
  const existing = state.request.interventions.find((item) => item.asset_id === assetId && item.year === year);
  if (existing) Object.assign(existing, { action, priority });
  else state.request.interventions.push({ asset_id: assetId, action, year, priority });
  toast("Intervention added to the programme");
  renderPlan();
}

function renderPlan() {
  state.request ||= defaultRequest();
  $("#scenarioName").value = state.request.name;
  const guided = state.request.mode === "guided";
  const challenge = guided ? state.config.challenges.find((item) => item.id === state.request.challenge_id) : null;
  $("#objectivePanel").classList.toggle("hidden", !challenge);
  if (challenge) $("#objectivePanel").innerHTML = `<b>${challenge.name} objectives</b>${challenge.objectives.map((item) => `<span>◉ ${item.label}</span>`).join("")}`;

  $("#weightControls").innerHTML = weightDefinitions.map(([key, label]) => `<label>${label}<span><input class="weight-input" data-key="${key}" type="number" min="0" max="100" value="${state.request.value_weights[key]}"><i>%</i></span></label>`).join("");
  $$(".weight-input").forEach((input) => input.oninput = () => { state.request.value_weights[input.dataset.key] = +input.value; updateWeightTotal(); });
  updateWeightTotal();

  $("#policyControls").innerHTML = policyDefinitions.map(([key, label, unit, min, max, step]) => `<label>${label}<span><input class="policy-input" data-key="${key}" type="number" min="${min}" max="${max}" step="${step}" value="${state.request.policies[key]}"><i>${unit}</i></span></label>`).join("") + `
    <label>Failure response strategy<span><select id="failureResponse"><option value="emergency_repair">Emergency repair</option><option value="isolate_and_reroute">Isolate & reroute</option><option value="defer_noncritical">Defer non-critical repairs</option></select></span></label>
    <label>Simulation horizon<span><input id="horizonYears" type="number" min="1" max="25" value="${state.request.horizon_years}"><i>years</i></span></label>
    <label>Random seed<span><input id="randomSeed" type="number" min="0" value="${state.request.random_seed}"><i>repeatable</i></span></label>`;
  $$(".policy-input").forEach((input) => input.oninput = () => { state.request.policies[input.dataset.key] = +input.value; });
  $("#failureResponse").value = state.request.policies.failure_response;
  $("#failureResponse").onchange = () => { state.request.policies.failure_response = $("#failureResponse").value; };
  $("#horizonYears").oninput = () => { state.request.horizon_years = +$("#horizonYears").value; };
  $("#randomSeed").oninput = () => { state.request.random_seed = +$("#randomSeed").value; };
  renderEvents(); renderInterventions(); renderStatutory();
}

function updateWeightTotal() {
  const total = Object.values(state.request.value_weights).reduce((sum, value) => sum + Number(value), 0);
  $("#weightTotal").textContent = `${total}%`;
  $("#weightTotal").classList.toggle("warn", total !== 100);
}

function renderEvents() {
  if (!state.request.events.length) {
    $("#eventList").innerHTML = `<p class="empty-row">No facilitator-selected events. Random asset failures still occur.</p>`;
    return;
  }
  $("#eventList").innerHTML = state.request.events.map((event, index) => `<div class="event-row"><select data-field="event_type" data-i="${index}">${state.config.events.map((item) => `<option value="${item.id}" ${item.id === event.event_type ? "selected" : ""}>${item.name}</option>`).join("")}</select><label>Round<input data-field="year" data-i="${index}" type="number" min="1" max="25" value="${event.year}"></label><label>Severity<input data-field="severity" data-i="${index}" type="number" min="0.25" max="2" step="0.25" value="${event.severity}"></label><button class="remove-event" data-i="${index}">×</button></div>`).join("");
  $$("#eventList select,#eventList input").forEach((input) => input.onchange = () => { state.request.events[+input.dataset.i][input.dataset.field] = input.dataset.field === "event_type" ? input.value : +input.value; });
  $$(".remove-event").forEach((button) => button.onclick = () => { state.request.events.splice(+button.dataset.i, 1); renderEvents(); });
}

function renderInterventions() {
  $("#planCount").textContent = state.request.interventions.length;
  if (!state.request.interventions.length) { $("#interventionList").innerHTML = `<p class="empty-row">Add an asset from the World view.</p>`; return; }
  $("#interventionList").innerHTML = state.request.interventions.sort((a, b) => a.year - b.year).map((item, index) => {
    const asset = state.assets.find((a) => a.id === item.asset_id);
    return `<div class="plan-row"><span><b>${asset?.name || item.asset_id}</b><small>Round ${item.year} · priority ${item.priority}</small></span><select data-i="${index}"><option ${item.action === "inspect" ? "selected" : ""}>inspect</option><option ${item.action === "maintain" ? "selected" : ""}>maintain</option><option ${item.action === "refurbish" ? "selected" : ""}>refurbish</option><option ${item.action === "replace" ? "selected" : ""}>replace</option></select><button data-i="${index}">×</button></div>`;
  }).join("");
  $$("#interventionList select").forEach((el) => el.onchange = () => { state.request.interventions[+el.dataset.i].action = el.value; });
  $$("#interventionList button").forEach((el) => el.onclick = () => { state.request.interventions.splice(+el.dataset.i, 1); renderInterventions(); });
}

function renderStatutory() {
  const items = state.config.requirements.filter((item) => item.kind === "statutory");
  $("#statutoryList").innerHTML = items.map((item) => `<div class="guardrail"><b>${item.name}</b><small>${item.description}</small><span>Threshold proxy: ${item.metric.replaceAll("_", " ")} ≤ ${item.threshold}</span></div>`).join("");
}

async function runSimulation() {
  const total = Object.values(state.request.value_weights).reduce((sum, value) => sum + Number(value), 0);
  if (total <= 0) return toast("Value weights must total more than zero", true);
  state.request.name = $("#scenarioName").value.trim() || "Working scenario";
  const button = $("#runSimulation"); button.disabled = true; button.textContent = "Simulating…";
  try {
    state.result = await api("/api/simulate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(state.request) });
    state.timelineIndex = state.result.timeline.length - 1;
    toast("Scenario complete — debrief ready"); show("results");
  } catch (error) { toast(`Simulation failed: ${error.message}`, true); }
  finally { button.disabled = false; button.textContent = "Run scenario"; }
}

function renderResults() {
  $("#noResults").classList.toggle("hidden", !!state.result);
  $("#resultsBody").classList.toggle("hidden", !state.result);
  if (!state.result) return;
  const summary = state.result.summary;
  $("#resultTitle").textContent = state.result.scenario.name;
  const cards = [
    ["Value", summary.final_value_score, "score"], ["Service", summary.final_service_score, "score"],
    ["Customer", summary.final_customer_score, "score"], ["Environment", summary.final_environment_score, "score"],
    ["Compliance", summary.final_compliance_score, "score"], ["Total CAPEX", money(summary.total_capex_m), "money"],
  ];
  $("#scoreCards").innerHTML = cards.map(([label, value, type]) => `<div class="score-card ${type}"><span>${label}</span><strong>${value}${type === "score" ? "" : ""}</strong><small>${type === "score" ? "out of 100" : "over horizon"}</small></div>`).join("");
  $("#timelineSlider").max = state.result.timeline.length - 1;
  $("#timelineSlider").value = state.timelineIndex;
  renderTimelineYear(); renderTrajectory(); renderDebrief();
}

function renderTimelineYear() {
  const year = state.result.timeline[state.timelineIndex];
  $("#timelineYear").textContent = year.year;
  $("#timelineSlider").value = state.timelineIndex;
  const eventHtml = year.events.length ? year.events.map((event) => `<span class="event-chip">${event.replaceAll("_", " ")}</span>`).join("") : `<span class="quiet">No scripted shock</span>`;
  $("#yearDetail").innerHTML = `<div class="year-summary"><div><p class="eyebrow">Round ${year.step}</p><h2>${year.failures.length} failures · ${year.completed_interventions.length} completed · ${year.deferred_interventions.length} deferred</h2><div>${eventHtml}</div></div><div class="year-score"><span>Value</span><strong>${year.value_score}</strong></div></div>
    <div class="year-kpis"><div><span>CAPEX</span><b>${money(year.capex_m)}</b></div><div><span>OPEX</span><b>${money(year.opex_m)}</b></div><div><span>Interruptions</span><b>${year.metrics.interruptions_minutes} min</b></div><div><span>Pollution</span><b>${year.metrics.pollution_incidents}</b></div><div><span>Leakage</span><b>${year.metrics.leakage_ml_day} Ml/d</b></div><div><span>Gearing</span><b>${year.metrics.gearing_pct}%</b></div></div>
    <div class="round-columns"><div><h3>Operations log</h3>${[...year.completed_interventions.map((item) => `✓ ${item.action} · ${item.asset_name}`), ...year.deferred_interventions.map((item) => `↷ deferred ${item.action} · ${item.asset_name || item.asset_id}`)].map((line) => `<p>${line}</p>`).join("") || "<p>No planned intervention activity.</p>"}</div><div><h3>Failures and response</h3>${year.failures.slice(0, 8).map((item) => `<p><b>${item.asset_name}</b><small>${item.response.replaceAll("_", " ")} · ${money(item.repair_cost_m, 2)}</small></p>`).join("") || "<p>No stochastic failures this round.</p>"}</div></div>`;
  $("#requirementResults").innerHTML = year.requirements.map((item) => `<div class="requirement-row"><span><b>${item.name}</b><small>${item.kind} · ${item.adjustable ? "adjustable policy" : "non-adjustable proxy"}</small></span><strong class="${item.status}">${item.status}</strong><i>${item.value} / ${item.threshold}</i></div>`).join("");
}

function renderTrajectory() {
  const points = state.result.timeline.map((row) => row.value_score);
  const w = 640, h = 220, p = 28;
  const poly = points.map((v, i) => `${p + i * (w - p * 2) / Math.max(1, points.length - 1)},${h - p - v / 100 * (h - p * 2)}`).join(" ");
  $("#trajectory").innerHTML = `<svg viewBox="0 0 ${w} ${h}" class="trajectory"><line x1="${p}" y1="${h-p}" x2="${w-p}" y2="${h-p}"/><line x1="${p}" y1="${p}" x2="${p}" y2="${h-p}"/><polyline points="${poly}"/>${points.map((v, i) => `<circle cx="${p + i * (w - p * 2) / Math.max(1, points.length - 1)}" cy="${h - p - v / 100 * (h - p * 2)}" r="4"><title>${state.result.timeline[i].year}: ${v}</title></circle>`).join("")}</svg>`;
  $("#finalAssets").innerHTML = state.result.final_assets.slice(0, 8).map((asset) => `<div class="residual-row"><span><b>${asset.name}</b><small>Est. ${asset.estimated_condition} · true ${asset.true_condition}${asset.condition_revealed ? " · inspected" : " · revealed in debrief"}</small></span><strong>${money(asset.annual_risk_m, 2)}/y</strong></div>`).join("");
}

function renderDebrief() {
  const result = state.result;
  let html = result.objective_results.length ? `<div class="objective-results">${result.objective_results.map((item) => `<p class="${item.passed ? "pass" : "fail"}">${item.passed ? "✓" : "×"} ${item.label}<small>Actual: ${item.value}</small></p>`).join("")}</div>` : `<p>Open sandbox run: use comparison to test a changed policy or intervention portfolio against this baseline.</p>`;
  html += `<h3>Decision prompts</h3><ul><li>Which spend prevented risk, and which only responded after failure?</li><li>Did inspections materially change the intervention programme?</li><li>Which customer or environmental consequence was displaced by a financial choice?</li><li>Were statutory proxies protected, or treated like adjustable policy?</li></ul><p class="privacy-note">No player name, email or identifiable record is collected.</p>`;
  $("#debrief").innerHTML = html;
}

function saveScenario() {
  const entry = { request: structuredClone(state.request), summary: state.result.summary, savedAt: new Date().toISOString() };
  state.saved = [...state.saved.filter((item) => item.request.name !== entry.request.name), entry].slice(-4);
  localStorage.setItem("sww-scenarios-v07", JSON.stringify(state.saved));
  toast("Scenario saved locally for comparison");
}

function renderSaved() {
  if (!state.saved.length) {
    $("#savedScenarios").innerHTML = `<article class="mode-card"><h3>No saved scenarios</h3><p>Run and save alternatives. Data stays in this browser.</p></article>`;
    $("#comparisonResult").innerHTML = `<div class="empty-state"><b>Save at least two scenarios</b><p>Run a scenario, save it, adjust the plan and run again.</p></div>`;
    return;
  }
  $("#savedScenarios").innerHTML = state.saved.map((item, index) => `<article class="saved-card"><label><input type="checkbox" class="compare-check" data-i="${index}" ${state.saved.length <= 4 ? "checked" : ""}><span></span></label><div><p class="eyebrow">${item.request.mode}</p><h3>${item.request.name}</h3><p>Value ${item.summary.final_value_score} · failures ${item.summary.total_failures} · CAPEX ${money(item.summary.total_capex_m)}</p></div><button class="remove-saved" data-i="${index}">×</button></article>`).join("") + `<button class="primary compare-button" id="runComparison">Compare selected futures</button>`;
  $$(".remove-saved").forEach((button) => button.onclick = () => { state.saved.splice(+button.dataset.i, 1); localStorage.setItem("sww-scenarios-v07", JSON.stringify(state.saved)); renderSaved(); });
  $("#runComparison").onclick = runComparison;
}

async function runComparison() {
  const selected = $$(".compare-check:checked").map((input) => state.saved[+input.dataset.i].request);
  if (selected.length < 2) return toast("Select at least two scenarios", true);
  try {
    const result = await api("/api/compare", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ scenarios: selected }) });
    const columns = ["final_value_score", "final_service_score", "final_customer_score", "final_environment_score", "final_compliance_score", "total_failures", "total_capex_m", "final_gearing_pct"];
    $("#comparisonResult").innerHTML = `<div class="panel-title"><div><p class="eyebrow">Highest synthetic value score</p><h2>${result.winner}</h2></div><span class="tag calculated">comparison</span></div><p>${result.basis}</p><div class="comparison-table"><table><thead><tr><th>Metric</th>${result.items.map((item) => `<th>${item.name}</th>`).join("")}</tr></thead><tbody>${columns.map((key) => `<tr><td>${key.replaceAll("_", " ")}</td>${result.items.map((item) => `<td>${key.endsWith("_m") ? money(item[key]) : item[key]}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
  } catch (error) { toast(`Comparison failed: ${error.message}`, true); }
}

function exportCsv() {
  const rows = [["year", "value_score", "service_score", "customer_score", "environment_score", "compliance_score", "failures", "capex_m", "opex_m", "leakage_ml_day", "gearing_pct"]];
  state.result.timeline.forEach((row) => rows.push([row.year, row.value_score, row.metrics.service_score, row.metrics.customer_score, row.metrics.environment_score, row.compliance_score, row.failures.length, row.capex_m, row.opex_m, row.metrics.leakage_ml_day, row.metrics.gearing_pct]));
  const blob = new Blob([rows.map((row) => row.join(",")).join("\n")], { type: "text/csv" });
  const link = document.createElement("a"); link.href = URL.createObjectURL(blob); link.download = `${state.result.scenario.name.replace(/[^a-z0-9]+/gi, "-").toLowerCase()}-timeline.csv`; link.click(); URL.revokeObjectURL(link.href);
}

async function boot() {
  try {
    [state.config, state.assets] = await Promise.all([api("/api/config"), api("/api/assets").then((data) => data.items)]);
    state.request = defaultRequest();
    renderChallenges(); renderAssets(); renderPlan(); renderSaved();
    $("#limitations").innerHTML = state.config.model_limitations.map((item) => `<li>${item}</li>`).join("");
  } catch (error) {
    document.querySelector("main").innerHTML = `<article class="empty-page"><h1>Application could not start</h1><p>${error.message}</p></article>`;
  }
}

$$('[data-view]').forEach((button) => button.onclick = () => show(button.dataset.view));
$("#guidedStart").onclick = $("#guidedCard").onclick = () => $("#challengePanel").classList.remove("hidden");
$("#closeChallenges").onclick = () => $("#challengePanel").classList.add("hidden");
$("#sandboxStart").onclick = $("#sandboxCard").onclick = () => selectMode("sandbox");
$("#systemFilter").onchange = renderAssets; $("#assetSearch").oninput = renderAssets;
$("#addEvent").onclick = () => { state.request.events.push({ event_type: "drought", year: 2, severity: 1 }); renderEvents(); };
$("#runSimulation").onclick = runSimulation;
$("#timelineSlider").oninput = () => { state.timelineIndex = +$("#timelineSlider").value; renderTimelineYear(); };
$("#prevYear").onclick = () => { state.timelineIndex = clamp(state.timelineIndex - 1, 0, state.result.timeline.length - 1); renderTimelineYear(); };
$("#nextYear").onclick = () => { state.timelineIndex = clamp(state.timelineIndex + 1, 0, state.result.timeline.length - 1); renderTimelineYear(); };
$("#saveScenario").onclick = saveScenario; $("#exportCsv").onclick = exportCsv;
$("#clearSaved").onclick = () => { state.saved = []; localStorage.removeItem("sww-scenarios-v07"); renderSaved(); };

boot();

````

## `public/styles.css`

````css
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
:root{--ink:#15322e;--muted:#667d78;--paper:#fff;--bg:#f3f7f5;--line:#d8e5e1;--teal:#087f6c;--mint:#20b99a;--navy:#123e55;--amber:#d39a27;--red:#c8534f;--blue:#3d74b8;--shadow:0 14px 45px #173f3813;font-family:'DM Sans',sans-serif;color:var(--ink);background:var(--bg);font-synthesis:none}*{box-sizing:border-box}body{margin:0}button,input,select{font:inherit}button{cursor:pointer}.topbar{height:72px;display:flex;align-items:center;padding:0 4vw;gap:30px;background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:30}.brand{display:flex;align-items:center;gap:11px;border:0;background:none;text-align:left;color:var(--ink);min-width:260px}.brand-mark{width:39px;height:39px;border-radius:15px;background:linear-gradient(145deg,#22c1a2,#087f6c);display:grid;place-items:center;color:white;font:800 18px Manrope;box-shadow:0 8px 20px #0d8b7540}.brand b,.brand small{display:block}.brand b{font-family:Manrope}.brand small{font-size:10px;color:var(--muted);margin-top:2px}.topbar nav{align-self:stretch;display:flex}.topbar nav button{border:0;background:none;padding:0 15px;color:var(--muted);font-weight:700;border-bottom:3px solid transparent}.topbar nav button:hover,.topbar nav button.active{color:var(--teal);border-bottom-color:var(--mint)}.model-badge{margin-left:auto;font-size:11px;color:var(--muted);display:flex;gap:7px;align-items:center}.model-badge i{width:8px;height:8px;border-radius:50%;background:var(--amber);box-shadow:0 0 0 5px #d39a2720}main{max-width:1500px;margin:auto;padding:34px 4vw 70px}.view{display:none}.view.active{display:block}.hero{background:linear-gradient(135deg,#103d52,#086e67);color:#fff;border-radius:25px;padding:50px;display:flex;justify-content:space-between;align-items:center;gap:40px;position:relative;overflow:hidden;box-shadow:0 24px 60px #143d5828}.hero:after{content:'';position:absolute;width:420px;height:420px;border:90px solid #fff000d;border-radius:50%;right:-180px;top:-220px}.hero>div:first-child{max-width:830px;z-index:1}.eyebrow{margin:0;color:#2bc5aa;text-transform:uppercase;letter-spacing:1.6px;font-size:10px;font-weight:800}.hero h1,.page-head h1{font:800 clamp(32px,4.6vw,58px)/1.06 Manrope;margin:9px 0 17px;letter-spacing:-2px}.hero p{max-width:780px;color:#d4ece8;line-height:1.6}.hero-actions{display:flex;gap:10px;margin:24px 0 10px}.primary,.secondary,.text-button{border-radius:9px;padding:10px 15px;font-weight:800}.primary{background:var(--teal);border:1px solid var(--teal);color:white}.primary:hover{background:#086b5d}.secondary{background:#fff;border:1px solid var(--teal);color:var(--teal)}.secondary.inverse{background:#ffffff12;color:#fff;border-color:#ffffff66}.text-button{border:0;background:none;color:var(--teal)}button:disabled{opacity:.55;cursor:wait}.disclaimer{font-size:11px!important;color:#aed0ca!important}.hero-score{min-width:230px;padding:24px;background:#ffffff12;border:1px solid #ffffff25;border-radius:18px;z-index:1}.hero-score>span,.hero-score>strong,.hero-score>small{display:block}.hero-score strong{font:800 55px Manrope;margin:2px 0}.mini-grid{display:grid;grid-template-columns:1fr 1fr;gap:7px;margin-top:18px}.mini-grid span{padding:7px;background:#ffffff13;border-radius:7px;font-size:10px}.section-head,.page-head,.panel-title{display:flex;justify-content:space-between;align-items:flex-start;gap:25px}.section-head{margin:32px 0 15px}.section-head h2,.panel h2,.table-card h2{font:700 22px Manrope;margin:6px 0}.page-head{align-items:flex-end;margin-bottom:20px}.page-head h1{font-size:40px;margin-bottom:8px}.page-head p{color:var(--muted);max-width:850px}.mode-grid,.challenge-grid,.learning-grid,.results-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}.mode-card,.challenge-card,.panel,.table-card,.map-card,.asset-detail,.timeline-card,.saved-card{background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow)}.mode-card{padding:27px;position:relative;overflow:hidden}.mode-card:after{content:'';position:absolute;width:120px;height:120px;border-radius:50%;right:-45px;top:-45px;background:#20b99a12}.mode-card h3,.challenge-card h3,.saved-card h3{font:700 23px Manrope;margin:10px 0}.mode-card p,.challenge-card p{color:var(--muted);line-height:1.55}.mode-icon{display:grid;place-items:center;width:42px;height:42px;border-radius:13px;background:#e4f7f1;color:var(--teal);font-size:24px}.panel{padding:24px}.panel.hidden,.hidden{display:none!important}.challenge-grid{grid-template-columns:repeat(3,1fr)}.challenge-card{padding:23px}.challenge-card ul{padding-left:18px;color:var(--muted);min-height:85px;font-size:12px}.provenance-strip{display:flex;gap:25px;flex-wrap:wrap;margin-top:20px;padding:16px 20px;background:#fff;border:1px solid var(--line);border-radius:13px;font-size:11px;color:var(--muted)}.dot,.asset-dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px}.simulated{background:#fff0ce!important;color:#8d630e!important}.calculated{background:#ddf6ee!important;color:#087f6c!important}.real{background:#e7f0ff!important;color:#3469aa!important}.dot.simulated{background:var(--amber)!important}.dot.calculated{background:var(--mint)!important}.dot.real{background:var(--blue)!important}.filters,.run-box,.result-actions{display:flex;gap:9px;align-items:center}.filters input,.filters select,.run-box input{border:1px solid var(--line);padding:10px;border-radius:8px;background:#fff}.run-box label{font-size:10px;color:var(--muted)}.run-box input{display:block;margin-top:4px}.world-grid{display:grid;grid-template-columns:minmax(600px,1fr) 350px;gap:18px;min-height:600px}.map-card{padding:18px}.asset-map{height:530px;position:relative;border-radius:13px;overflow:hidden;background:linear-gradient(150deg,#d8ece7,#edf5ed);border:1px solid #cfe1dd}.asset-map:before{content:'';position:absolute;inset:8% 6%;border-radius:50% 20% 55% 30%;background:#dce7cc;transform:rotate(-7deg);box-shadow:inset 0 0 50px #759a6d15}.coast{position:absolute;right:-4%;top:4%;width:32%;height:96%;background:#cfe7ef;border-radius:60% 0 0 55%}.map-key{display:flex;gap:15px;margin-bottom:12px;font-size:10px;color:var(--muted)}.asset-dot.good,.map-asset.good{background:var(--mint)}.asset-dot.watch,.map-asset.watch{background:var(--amber)}.asset-dot.poor,.map-asset.poor{background:var(--red)}.map-asset{position:absolute;width:13px;height:13px;border:2px solid #fff;border-radius:50%;transform:translate(-50%,-50%);box-shadow:0 2px 6px #0005;z-index:3}.map-asset:hover{transform:translate(-50%,-50%) scale(1.7);z-index:5}.map-label{position:absolute;color:#456b6244;font:800 19px Manrope;letter-spacing:4px}.map-label.north{top:15px;right:15px;font-size:12px}.map-label.kent{top:33%;left:35%}.map-label.sussex{bottom:23%;left:22%;font-size:14px}.asset-detail{padding:25px}.asset-detail label{display:block;font-size:11px;color:var(--muted);margin-top:13px}.asset-detail select,.asset-detail input{width:100%;padding:9px;border:1px solid var(--line);border-radius:7px;margin-top:5px}.metric-grid,.year-kpis{display:grid;grid-template-columns:1fr 1fr;gap:9px}.metric-grid div,.year-kpis div{background:#f4f8f7;padding:11px;border-radius:9px}.metric-grid span,.metric-grid b,.year-kpis span,.year-kpis b{display:block}.metric-grid span,.year-kpis span{font-size:9px;color:var(--muted);text-transform:uppercase}.uncertainty-note{background:#fff7e8;border-left:3px solid var(--amber);padding:11px;margin-top:14px;font-size:11px}.uncertainty-note p{margin:3px 0;color:var(--muted)}.mini-form{display:grid;grid-template-columns:1fr 1fr;gap:8px}.table-card{margin-top:18px;overflow:hidden}.table-head{padding:17px 21px;display:flex;justify-content:space-between;color:var(--muted);font-size:11px}.table-head b{color:var(--ink)}.asset-table-wrap{max-height:520px;overflow:auto}table{width:100%;border-collapse:collapse}th,td{padding:11px 15px;border-top:1px solid #edf2f0;text-align:left;font-size:12px}th{position:sticky;top:0;background:#f8fbfa;color:var(--muted);font-size:9px;text-transform:uppercase;z-index:2}td b,td small{display:block}td small{color:var(--muted);margin-top:2px}.condition{display:inline-grid;place-items:center;width:31px;height:25px;border-radius:6px;font-weight:800}.c1,.c2{background:#e0f7ef;color:#087f6c}.c3{background:#fff0ce;color:#8d630e}.c4,.c5{background:#fde6e4;color:#ad403b}.tag,.pill{display:inline-block;border-radius:999px;padding:4px 8px;font-size:9px;font-style:normal;font-weight:800;text-transform:uppercase;letter-spacing:.5px;background:#edf3f1;color:var(--muted)}.tag.water{background:#e7f0ff;color:#3469aa}.tag.wastewater{background:#f1e8ff;color:#7450a7}.tag.policy{background:#ddf6ee;color:var(--teal)}.tag.locked{background:#fde6e4;color:#ad403b}.tag.guided{background:#e7f0ff;color:#3469aa}.pill.warn{background:#fde6e4;color:var(--red)}.icon-button{border:0;background:#e4f7f1;color:var(--teal);border-radius:7px;padding:6px 9px}.empty-state,.empty-page{text-align:center;color:var(--muted);padding:70px 25px}.empty-state b,.empty-page h1{color:var(--ink)}.empty-page span{font-size:50px;color:#9fbcb5}.objective-panel{display:flex;gap:18px;align-items:center;flex-wrap:wrap;background:#e8f2ff;border:1px solid #c9dcf3;padding:13px 18px;border-radius:11px;margin-bottom:18px;font-size:11px}.strategy-layout{display:grid;grid-template-columns:minmax(550px,1fr) 390px;gap:18px}.strategy-layout>div{display:flex;flex-direction:column;gap:18px}.strategy-layout aside{display:flex;flex-direction:column;gap:18px}.sticky{position:sticky;top:90px}.helper{font-size:11px;color:var(--muted)}.weight-grid,.control-grid{display:grid;grid-template-columns:1fr 1fr;gap:11px}.weight-grid label,.control-grid label{font-size:10px;color:var(--muted)}.weight-grid label span,.control-grid label span{display:flex;align-items:center;border:1px solid var(--line);border-radius:8px;margin-top:5px;background:#fff}.weight-grid input,.control-grid input,.control-grid select{width:100%;border:0;padding:9px;background:transparent}.weight-grid i,.control-grid i{font-style:normal;padding:0 9px;color:#8ba09c;white-space:nowrap}.event-row{display:grid;grid-template-columns:1.5fr 1fr 1fr 32px;gap:8px;padding:9px 0;border-top:1px solid #edf2f0;align-items:end}.event-row select,.event-row input{width:100%;padding:8px;border:1px solid var(--line);border-radius:7px}.event-row label{font-size:9px;color:var(--muted)}.event-row label input{display:block;margin-top:3px}.event-row button,.plan-row button,.remove-saved{border:0;background:#fff0ef;color:var(--red);border-radius:7px;padding:8px}.empty-row{padding:15px;background:#f5f9f8;color:var(--muted);border-radius:8px;font-size:11px}.plan-row{display:grid;grid-template-columns:1fr 100px 32px;gap:7px;align-items:center;padding:10px 0;border-top:1px solid #edf2f0}.plan-row b,.plan-row small{display:block}.plan-row small{color:var(--muted)}.plan-row select{padding:7px;border:1px solid var(--line);border-radius:7px}.wide{width:100%;margin-top:13px}.statutory{border-color:#efcdca}.guardrail{padding:10px 0;border-top:1px solid #f2e3e1}.guardrail b,.guardrail small,.guardrail span{display:block}.guardrail small{color:var(--muted);margin:4px 0}.guardrail span{font-size:10px;color:var(--red)}.score-cards{display:grid;grid-template-columns:repeat(6,1fr);gap:11px;margin-bottom:17px}.score-card{background:#fff;border:1px solid var(--line);border-radius:13px;padding:16px}.score-card span,.score-card strong,.score-card small{display:block}.score-card span,.score-card small{font-size:9px;color:var(--muted);text-transform:uppercase}.score-card strong{font:800 25px Manrope;margin:5px 0}.timeline-card{padding:22px;margin-bottom:18px}.timeline-top{display:grid;grid-template-columns:40px 100px 1fr 40px;gap:13px;align-items:center}.timeline-top span,.timeline-top strong{display:block}.timeline-top span{font-size:9px;color:var(--muted);text-transform:uppercase}.timeline-top strong{font:800 23px Manrope}.timeline-top input{accent-color:var(--teal)}.round{width:38px;height:38px;border:1px solid var(--line);border-radius:50%;background:#fff;color:var(--teal)}.year-summary{display:flex;justify-content:space-between;align-items:center;margin:22px 0 13px;padding-top:18px;border-top:1px solid var(--line)}.year-summary h2{font:700 21px Manrope;margin:5px 0}.year-score{background:#e4f7f1;padding:12px 18px;border-radius:12px;text-align:center}.year-score span,.year-score strong{display:block}.year-score span{font-size:9px;color:var(--muted)}.year-score strong{font:800 30px Manrope;color:var(--teal)}.event-chip{display:inline-block;padding:4px 8px;background:#fff0ce;color:#8d630e;border-radius:999px;font-size:9px;margin-right:5px;text-transform:uppercase}.quiet{color:var(--muted);font-size:11px}.year-kpis{grid-template-columns:repeat(6,1fr)}.round-columns{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:18px}.round-columns>div{background:#f7faf9;padding:15px;border-radius:10px}.round-columns h3{margin-top:0}.round-columns p{font-size:11px}.round-columns small{display:block;color:var(--muted)}.trajectory{width:100%;height:230px}.trajectory line{stroke:#d7e5e1;stroke-width:1}.trajectory polyline{fill:none;stroke:var(--teal);stroke-width:3}.trajectory circle{fill:var(--mint)}.requirement-row,.residual-row{display:grid;grid-template-columns:1fr auto auto;gap:10px;padding:10px 0;border-top:1px solid #edf2f0;align-items:center;font-size:11px}.requirement-row b,.requirement-row small,.residual-row b,.residual-row small{display:block}.requirement-row small,.residual-row small{color:var(--muted)}.requirement-row strong{padding:4px 7px;border-radius:999px;font-size:9px}.requirement-row strong.met{background:#ddf6ee;color:var(--teal)}.requirement-row strong.at-risk{background:#fff0ce;color:#8d630e}.requirement-row strong.breached{background:#fde6e4;color:var(--red)}.requirement-row i{font-style:normal;color:var(--muted)}.objective-results p{padding:8px;border-radius:8px}.objective-results p.pass{background:#e9f8f3}.objective-results p.fail{background:#fff0ef}.objective-results small{display:block;margin-left:18px}.privacy-note{padding:10px;background:#f4f8f7;border-radius:8px;font-size:10px}.saved-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:18px}.saved-card{padding:17px;display:flex;gap:10px;position:relative}.saved-card label input{display:none}.saved-card label span{display:block;width:18px;height:18px;border:1px solid var(--line);border-radius:5px}.saved-card label input:checked+span{background:var(--teal);box-shadow:inset 0 0 0 4px #fff}.saved-card h3{font-size:17px;margin:4px 0}.saved-card p{font-size:10px;color:var(--muted)}.saved-card .remove-saved{position:absolute;right:8px;top:8px}.compare-button{grid-column:1/-1;justify-self:start}.comparison-table{overflow:auto}.learning-grid{align-items:start}.line-sight{list-style:none;padding:0;counter-reset:step}.line-sight li{display:grid;grid-template-columns:30px 1fr;padding:13px 0;border-top:1px solid #edf2f0;counter-increment:step}.line-sight li:before{content:counter(step);width:23px;height:23px;display:grid;place-items:center;border-radius:50%;background:#e4f7f1;color:var(--teal);font-weight:800}.line-sight b,.line-sight span{display:block}.line-sight span{color:var(--muted);font-size:11px;margin-top:3px}.lesson{padding:10px 0;border-top:1px solid #edf2f0}.lesson p{margin:4px 0}.limitations{margin-top:18px}.limitations li{margin:8px 0;color:var(--muted)}#toast{position:fixed;right:25px;bottom:25px;background:var(--ink);color:#fff;padding:12px 17px;border-radius:9px;opacity:0;transform:translateY(20px);pointer-events:none;transition:.2s;z-index:50}#toast.show{opacity:1;transform:none}#toast.error{background:var(--red)}
@media(max-width:1100px){.topbar{padding:0 18px}.brand{min-width:200px}.model-badge{display:none}.score-cards{grid-template-columns:repeat(3,1fr)}.strategy-layout{grid-template-columns:1fr}.sticky{position:static}.challenge-grid{grid-template-columns:1fr 1fr}.saved-grid{grid-template-columns:1fr 1fr}.world-grid{grid-template-columns:1fr}.asset-detail{min-height:300px}}
@media(max-width:760px){.topbar{height:auto;flex-wrap:wrap;padding-top:9px}.topbar nav{order:3;width:100%;overflow:auto}.topbar nav button{padding:12px}.brand{flex:1}.hero{display:block;padding:29px}.hero-score{margin-top:20px}.hero-actions,.page-head{display:block}.hero-actions button,.page-head button{margin:4px 0}.mode-grid,.challenge-grid,.learning-grid,.results-grid{grid-template-columns:1fr}.provenance-strip{display:block}.provenance-strip span{display:block;margin:8px}.world-grid{display:block}.asset-map{height:420px}.asset-detail{margin-top:13px}.filters,.run-box{display:block}.filters input,.filters select,.run-box input{width:100%;margin:4px 0}.weight-grid,.control-grid{grid-template-columns:1fr}.event-row{grid-template-columns:1fr 1fr}.event-row select{grid-column:1/-1}.strategy-layout{display:block}.strategy-layout aside{margin-top:18px}.score-cards{grid-template-columns:1fr 1fr}.timeline-top{grid-template-columns:35px 75px 1fr 35px}.year-kpis{grid-template-columns:1fr 1fr}.round-columns{grid-template-columns:1fr}.saved-grid{grid-template-columns:1fr}.asset-table-wrap{overflow:auto}.asset-table-wrap table{min-width:800px}.map-label{font-size:12px!important}}

````
