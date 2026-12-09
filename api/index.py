"""
SOUTH WEALD WATER
Virtual Water Company Asset Management Sandbox

Version 0.5.2

Integrated asset deterioration, intervention modelling,
portfolio optimisation, financial modelling and governance.

All company and asset data is synthetic.
All engineering and financial models are illustrative.
"""

from datetime import datetime, timezone
from typing import Optional, List, Literal
import random

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


# ============================================================
# APPLICATION
# ============================================================

app = FastAPI(
    title="South Weald Water Asset Management Sandbox",
    version="0.5.2",
    description="Integrated virtual water company simulation"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)


# ============================================================
# COMPANY CONFIGURATION
# ============================================================

BASE_YEAR = 2026

COMPANY = {
    "name": "South Weald Water",
    "region": "Kent and Sussex",
    "country": "United Kingdom",
    "company_type": "Integrated Water and Wastewater",
    "version": "0.5.2",
    "base_year": BASE_YEAR,
    "simulation": True,
    "data_source": "synthetic"
}


# ============================================================
# UTILITIES
# ============================================================

def clamp(value, minimum, maximum):
    return max(minimum, min(maximum, value))


def rounded(value, places=3):
    return round(float(value), places)


def get_asset_or_404(asset_id):
    asset = ASSET_LOOKUP.get(asset_id)

    if asset is None:
        raise HTTPException(
            status_code=404,
            detail=f"Asset not found: {asset_id}"
        )

    return asset


# ============================================================
# GEOGRAPHY
# ============================================================

LOCATIONS = [
    ("Maidstone", 51.272, 0.529),
    ("Canterbury", 51.280, 1.078),
    ("Ashford", 51.146, 0.875),
    ("Tunbridge Wells", 51.132, 0.263),
    ("Sevenoaks", 51.272, 0.193),
    ("Hastings", 50.855, 0.573),
    ("Eastbourne", 50.768, 0.290),
    ("Brighton", 50.822, -0.137),
    ("Lewes", 50.873, 0.009),
    ("Crawley", 51.109, -0.187)
]

ASSET_TYPES = [
    "Water Treatment Works",
    "Wastewater Treatment Works",
    "Water Pumping Station",
    "Wastewater Pumping Station",
    "Reservoir",
    "Service Reservoir"
]


# ============================================================
# SYNTHETIC ASSET REGISTER
# ============================================================

def generate_assets():

    rng = random.Random(55000)
    result = []

    for index in range(141):

        town, latitude, longitude = (
            LOCATIONS[index % len(LOCATIONS)]
        )

        asset_type = (
            ASSET_TYPES[index % len(ASSET_TYPES)]
        )

        age = rng.randint(1, 75)

        condition = clamp(
            round(1 + age / 20),
            1,
            5
        )

        criticality = rng.randint(1, 5)

        probability = clamp(
            0.005 * age * condition,
            0.001,
            0.95
        )

        replacement_cost = rng.randint(
            250000,
            15000000
        )

        replacement_cost_m = (
            replacement_cost / 1000000
        )

        consequence_m = (
            replacement_cost_m * criticality / 5
        )

        risk_cost_m = probability * consequence_m
        risk_score = probability * criticality

        if risk_score >= 1.5:
            status = "critical"
        elif risk_score >= 0.6:
            status = "warning"
        else:
            status = "good"

        asset_lat = latitude + rng.uniform(
            -0.04, 0.04
        )

        asset_lon = longitude + rng.uniform(
            -0.04, 0.04
        )

        result.append({
            "id": f"SWW-{index + 1:04d}",
            "name": f"{town} {asset_type} {index + 1}",
            "type": asset_type,
            "asset_type_label": asset_type,
            "location": town,
            "latitude": rounded(asset_lat, 6),
            "longitude": rounded(asset_lon, 6),
            "geometry": {
                "type": "Point",
                "coordinates": [
                    rounded(asset_lon, 6),
                    rounded(asset_lat, 6)
                ]
            },
            "age": age,
            "age_years": age,
            "condition": condition,
            "condition_score": condition,
            "criticality": criticality,
            "failure_probability": rounded(
                probability, 4
            ),
            "probability_of_failure": rounded(
                probability, 4
            ),
            "replacement_cost": replacement_cost,
            "replacement_cost_m": rounded(
                replacement_cost_m, 3
            ),
            "consequence_cost_m": rounded(
                consequence_m, 3
            ),
            "risk_cost_m": rounded(
                risk_cost_m, 4
            ),
            "risk_score": rounded(
                risk_score, 4
            ),
            "status": status,
            "data_source": "simulated"
        })

    return result


ASSETS = generate_assets()

ASSET_LOOKUP = {
    asset["id"]: asset
    for asset in ASSETS
}


# ============================================================
# DETERIORATION MODEL
# ============================================================

def predict_asset(asset, years):

    years = max(0, int(years))

    future_age = asset["age_years"] + years

    deterioration_rate = 0.035

    future_condition = clamp(
        asset["condition_score"]
        + years * deterioration_rate,
        1,
        5
    )

    age_factor = 1 + years * 0.025

    condition_factor = (
        future_condition
        / max(asset["condition_score"], 1)
    )

    future_probability = clamp(
        asset["probability_of_failure"]
        * age_factor
        * condition_factor,
        0,
        0.95
    )

    future_risk_m = (
        future_probability
        * asset["consequence_cost_m"]
    )

    return {
        "asset_id": asset["id"],
        "years": years,
        "future_age": future_age,
        "future_condition": rounded(
            future_condition, 2
        ),
        "future_failure_probability": rounded(
            future_probability, 4
        ),
        "future_risk_m": rounded(
            future_risk_m, 4
        )
    }


# ============================================================
# INTERVENTION ASSUMPTIONS
# ============================================================

INTERVENTIONS = {
    "do_nothing": {
        "cost_factor": 0.0,
        "failure_multiplier": 1.0
    },
    "inspect": {
        "cost_factor": 0.005,
        "failure_multiplier": 1.0
    },
    "maintain": {
        "cost_factor": 0.03,
        "failure_multiplier": 0.80
    },
    "refurbish": {
        "cost_factor": 0.25,
        "failure_multiplier": 0.45
    },
    "replace": {
        "cost_factor": 1.0,
        "failure_multiplier": 0.10
    }
}


def evaluate_intervention(asset, action, years=10):

    if action not in INTERVENTIONS:
        raise ValueError(
            f"Unsupported intervention: {action}"
        )

    baseline = predict_asset(asset, years)
    strategy = INTERVENTIONS[action]

    cost_m = (
        asset["replacement_cost_m"]
        * strategy["cost_factor"]
    )

    intervention_probability = (
        baseline["future_failure_probability"]
        * strategy["failure_multiplier"]
    )

    intervention_risk_m = (
        intervention_probability
        * asset["consequence_cost_m"]
    )

    baseline_risk_m = baseline["future_risk_m"]

    risk_reduction_m = max(
        0,
        baseline_risk_m - intervention_risk_m
    )

    benefit_cost_proxy = (
        risk_reduction_m / cost_m
        if cost_m > 0
        else 0
    )

    return {
        "asset_id": asset["id"],
        "asset_name": asset["name"],
        "action": action,
        "horizon_years": years,
        "intervention_cost_m": rounded(
            cost_m, 4
        ),
        "baseline_future_risk_m": rounded(
            baseline_risk_m, 4
        ),
        "intervention_future_risk_m": rounded(
            intervention_risk_m, 4
        ),
        "annual_risk_reduction_m": rounded(
            risk_reduction_m, 4
        ),
        "benefit_cost_proxy": rounded(
            benefit_cost_proxy, 4
        ),
        "future_failure_probability": rounded(
            intervention_probability, 4
        ),
        "model": "illustrative deterministic"
    }


# ============================================================
# HEALTH AND COMPANY
# ============================================================

@app.get("/")
def home():
    return {
        "company": COMPANY["name"],
        "version": COMPANY["version"],
        "status": "running",
        "assets": len(ASSETS)
    }


@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "application": COMPANY["name"],
        "version": COMPANY["version"],
        "assets_loaded": len(ASSETS),
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }


@app.get("/api/company")
def company():
    return {
        **COMPANY,
        "asset_count": len(ASSETS)
    }


# ============================================================
# ASSET ENDPOINTS
# ============================================================

@app.get("/api/assets")
def get_assets(
    asset_type: Optional[str] = None,
    location: Optional[str] = None
):

    result = ASSETS

    if asset_type:
        result = [
            asset for asset in result
            if asset["type"].lower()
            == asset_type.lower()
        ]

    if location:
        result = [
            asset for asset in result
            if asset["location"].lower()
            == location.lower()
        ]

    return {
        "total": len(result),
        "assets": result,
        "items": result,
        "data_source": "simulated"
    }


@app.get("/api/assets/{asset_id}")
def get_asset(asset_id: str):
    return get_asset_or_404(asset_id)


@app.get("/api/assets/{asset_id}/forecast")
def asset_forecast(
    asset_id: str,
    years: int = Query(25, ge=1, le=50)
):

    asset = get_asset_or_404(asset_id)

    forecast = [
        predict_asset(asset, year)
        for year in range(years + 1)
    ]

    return {
        "asset": asset,
        "forecast": forecast,
        "model": "illustrative deterioration"
    }


@app.get("/api/assets/{asset_id}/interventions")
def asset_interventions(
    asset_id: str,
    years: int = Query(10, ge=1, le=50)
):

    asset = get_asset_or_404(asset_id)

    comparisons = [
        evaluate_intervention(
            asset,
            action,
            years
        )
        for action in INTERVENTIONS
    ]

    return {
        "asset": asset,
        "horizon_years": years,
        "interventions": comparisons
    }


# ============================================================
# PORTFOLIO SUMMARY
# ============================================================

@app.get("/api/portfolio")
def portfolio_summary():

    total_value = sum(
        asset["replacement_cost"]
        for asset in ASSETS
    )

    total_risk_m = sum(
        asset["risk_cost_m"]
        for asset in ASSETS
    )

    high_risk = sum(
        asset["risk_score"] >= 1.5
        for asset in ASSETS
    )

    medium_risk = sum(
        0.6 <= asset["risk_score"] < 1.5
        for asset in ASSETS
    )

    return {
        "total_assets": len(ASSETS),
        "replacement_value": total_value,
        "total_portfolio_risk_m": rounded(
            total_risk_m
        ),
        "high_risk_assets": high_risk,
        "medium_risk_assets": medium_risk,
        "low_risk_assets": (
            len(ASSETS) - high_risk - medium_risk
        ),
        "average_condition": rounded(
            sum(
                asset["condition_score"]
                for asset in ASSETS
            ) / len(ASSETS),
            2
        ),
        "average_age": rounded(
            sum(
                asset["age_years"]
                for asset in ASSETS
            ) / len(ASSETS),
            1
        )
    }


# ============================================================
# PORTFOLIO OPTIMISATION
# ============================================================

@app.get("/api/optimise")
def optimise(
    budget_m: float = Query(
        25, ge=0, le=10000
    ),
    years: int = Query(
        10, ge=1, le=50
    )
):

    candidates = []

    for asset in ASSETS:

        for action in [
            "maintain",
            "refurbish",
            "replace"
        ]:

            result = evaluate_intervention(
                asset,
                action,
                years
            )

            cost = result["intervention_cost_m"]
            benefit = result["annual_risk_reduction_m"]

            if cost > 0:
                result["priority_score"] = (
                    benefit / cost
                )

                candidates.append(result)

    candidates.sort(
        key=lambda item: item["priority_score"],
        reverse=True
    )

    selected = []
    selected_assets = set()

    spent = 0.0
    benefit = 0.0

    for candidate in candidates:

        asset_id = candidate["asset_id"]

        if asset_id in selected_assets:
            continue

        cost = candidate["intervention_cost_m"]

        if spent + cost <= budget_m + 1e-9:

            selected.append(candidate)
            selected_assets.add(asset_id)

            spent += cost

            benefit += candidate[
                "annual_risk_reduction_m"
            ]

    return {
        "budget_m": budget_m,
        "horizon_years": years,
        "selected_interventions": selected,
        "intervention_count": len(selected),
        "total_capex_m": rounded(spent),
        "annual_risk_reduction_m": rounded(
            benefit
        ),
        "remaining_budget_m": rounded(
            budget_m - spent
        ),
        "method": "greedy risk-benefit heuristic",
        "optimality_guaranteed": False,
        "data_source": "simulated"
    }


# ============================================================
# LEGACY INVESTMENT SIMULATION
# ============================================================

@app.get("/api/simulate")
def simulate(
    years: int = Query(10, ge=1, le=50),
    investment: float = Query(
        10000000, ge=0, le=1e12
    )
):

    baseline_risk = sum(
        asset["risk_score"]
        for asset in ASSETS
    )

    deterioration = 1 + years * 0.025

    investment_effect = min(
        0.8,
        investment / 100000000
    )

    future_risk = (
        baseline_risk
        * deterioration
        * (1 - investment_effect)
    )

    return {
        "simulation_years": years,
        "investment": investment,
        "baseline_risk": rounded(
            baseline_risk, 2
        ),
        "future_risk": rounded(
            future_risk, 2
        ),
        "risk_change": rounded(
            future_risk - baseline_risk,
            2
        ),
        "risk_reduction_percent": rounded(
            (
                (baseline_risk - future_risk)
                / baseline_risk * 100
            ) if baseline_risk else 0,
            2
        ),
        "model": "illustrative deterministic"
    }


# ============================================================
# FINANCIAL MODEL
# ============================================================

FINANCE = {
    "currency": "GBP",
    "annual_revenue": 85000000,
    "annual_opex": 45000000,
    "annual_capex": 25000000,
    "annual_debt_service": 8000000,
    "regulatory_capex_allowance_m": 25.0,
    "opening_debt_m": 180.0,
    "interest_rate_pct": 4.5
}


@app.get("/api/finance")
def finance():

    operating_surplus = (
        FINANCE["annual_revenue"]
        - FINANCE["annual_opex"]
    )

    return {
        **FINANCE,
        "operating_surplus": operating_surplus,
        "cash_after_capex_and_debt": (
            operating_surplus
            - FINANCE["annual_capex"]
            - FINANCE["annual_debt_service"]
        ),
        "data_source": "simulated"
    }


@app.get("/api/finance/baseline")
def finance_baseline():

    return {
        "revenue_m": 85.0,
        "opex_m": 45.0,
        "capex_m": 25.0,
        "regulatory_capex_allowance_m": 25.0,
        "opening_debt_m": 180.0,
        "interest_rate_pct": 4.5,
        "data_source": "simulated"
    }


# ============================================================
# CUSTOMER MODEL
# ============================================================

CUSTOMERS = {
    "population": 650000,
    "households": 280000,
    "per_capita_consumption_lpd": 145,
    "average_bill_gbp": 520,
    "water_poverty_pct": 12.0,
    "annual_population_growth_pct": 0.65,
    "data_source": "simulated"
}


@app.get("/api/customers/baseline")
def customer_baseline():
    return CUSTOMERS


# ============================================================
# ENVIRONMENTAL DATA
# ============================================================

@app.get("/api/environment/stations")
def environment_stations():

    return {
        "live": False,
        "count": 0,
        "items": [],
        "warning": (
            "Environment Agency API integration "
            "is not yet active."
        ),
        "data_source": "not_connected"
    }


# ============================================================
# GOVERNANCE
# ============================================================

@app.get("/api/governance/requirements")
def governance_requirements():

    return {
        "items": [
            {
                "id": "AM-001",
                "area": "Strategic Alignment",
                "basis": "ISO 55000",
                "requirement": (
                    "Connect organisational objectives "
                    "to asset management decisions."
                ),
                "status": "planned"
            },
            {
                "id": "AM-002",
                "area": "Lifecycle Management",
                "basis": "IAM Guidance",
                "requirement": (
                    "Evaluate lifecycle cost, "
                    "risk and performance."
                ),
                "status": "planned"
            },
            {
                "id": "AM-003",
                "area": "Asset Information",
                "basis": "GFMAM Landscape",
                "requirement": (
                    "Establish information ownership, "
                    "quality and traceability."
                ),
                "status": "planned"
            }
        ]
    }


@app.get("/api/governance/data-dictionary")
def data_dictionary():

    return {
        "items": [
            {
                "entity": "Asset",
                "field": "condition_score",
                "definition": (
                    "Synthetic asset condition score "
                    "from 1 to 5."
                ),
                "owner": "Asset Management",
                "quality_rule": "Value between 1 and 5",
                "refresh": "Simulation"
            },
            {
                "entity": "Asset",
                "field": "probability_of_failure",
                "definition": (
                    "Illustrative annual failure "
                    "probability."
                ),
                "owner": "Asset Management",
                "quality_rule": "Value between 0 and 1",
                "refresh": "Simulation"
            },
            {
                "entity": "Asset",
                "field": "risk_cost_m",
                "definition": (
                    "Illustrative monetised "
                    "annual risk exposure in GBP millions."
                ),
                "owner": "Asset Management",
                "quality_rule": "Non-negative",
                "refresh": "Calculated"
            }
        ]
    }


@app.get("/api/governance/regulatory-register")
def regulatory_register():

    return {
        "items": [
            {
                "topic": "Economic Regulation",
                "body": (
                    "Ofwat price controls, "
                    "performance commitments and "
                    "investment planning."
                ),
                "verification": (
                    "Current requirements and "
                    "applicability require verification."
                )
            },
            {
                "topic": "Drinking Water",
                "body": (
                    "Drinking water quality "
                    "and supply obligations."
                ),
                "verification": (
                    "Verify against applicable "
                    "legislation and DWI guidance."
                )
            },
            {
                "topic": "Environmental Protection",
                "body": (
                    "Abstraction, discharges "
                    "and environmental protection."
                ),
                "verification": (
                    "Verify against applicable "
                    "Environment Agency requirements."
                )
            }
        ]
    }


# ============================================================
# SCENARIO REQUEST MODELS
# ============================================================

class InterventionRequest(BaseModel):

    asset_id: str

    action: Literal[
        "inspect",
        "maintain",
        "refurbish",
        "replace"
    ]

    year: int = Field(
        default=1,
        ge=1,
        le=50
    )


class ScenarioRequest(BaseModel):

    name: str = "Investment Scenario"

    horizon_years: int = Field(
        default=10,
        ge=1,
        le=50
    )

    annual_capex_budget_m: float = Field(
        default=25,
        ge=0,
        le=10000
    )

    population_growth_pct: float = Field(
        default=0.65,
        ge=-5,
        le=10
    )

    climate_demand_uplift_pct: float = Field(
        default=0,
        ge=-50,
        le=100
    )

    efficiency_reduction_pct: float = Field(
        default=0,
        ge=0,
        le=100
    )

    tariff_change_pct: float = Field(
        default=0,
        ge=-100,
        le=100
    )

    interventions: List[
        InterventionRequest
    ] = Field(default_factory=list)


# ============================================================
# INTEGRATED SCENARIO EVALUATION
# ============================================================

@app.post("/api/scenarios/evaluate")
def evaluate_scenario(request: ScenarioRequest):

    horizon = request.horizon_years

    total_capex_m = 0.0
    annual_risk_reduction_m = 0.0

    results = []
    selected_assets = set()

    for intervention in request.interventions:

        asset = get_asset_or_404(
            intervention.asset_id
        )

        if asset["id"] in selected_assets:
            raise HTTPException(
                status_code=422,
                detail=(
                    "Duplicate intervention for "
                    + asset["id"]
                )
            )

        selected_assets.add(asset["id"])

        if intervention.year > horizon:
            raise HTTPException(
                status_code=422,
                detail=(
                    "Intervention year exceeds "
                    "scenario horizon"
                )
            )

        remaining_years = (
            horizon - intervention.year + 1
        )

        result = evaluate_intervention(
            asset,
            intervention.action,
            remaining_years
        )

        result["year"] = intervention.year

        total_capex_m += (
            result["intervention_cost_m"]
        )

        annual_risk_reduction_m += (
            result["annual_risk_reduction_m"]
        )

        results.append(result)

    total_budget_m = (
        request.annual_capex_budget_m
        * horizon
    )

    # Illustrative demand projection.

    population_factor = (
        1 + request.population_growth_pct / 100
    ) ** horizon

    climate_factor = (
        1 + request.climate_demand_uplift_pct / 100
    )

    efficiency_factor = (
        1 - request.efficiency_reduction_pct / 100
    )

    demand_factor = (
        population_factor
        * climate_factor
        * efficiency_factor
    )

    demand_change_pct = (
        demand_factor - 1
    ) * 100

    # Customer affordability proxy.

    future_bill = (
        CUSTOMERS["average_bill_gbp"]
        * (1 + request.tariff_change_pct / 100)
    )

    assumed_household_income = 35000

    bill_to_income_pct = (
        future_bill
        / assumed_household_income
        * 100
    )

    # Simplified discounted benefit proxy.

    discount_rate = 0.035

    annuity_factor = sum(
        1 / ((1 + discount_rate) ** year)
        for year in range(1, horizon + 1)
    )

    npv_benefit_m = (
        annual_risk_reduction_m
        * annuity_factor
    )

    npv_net_value_m = (
        npv_benefit_m
        - total_capex_m
    )

    # Simplified financial projection.

    debt_m = FINANCE["opening_debt_m"]

    finance_forecast = []

    for year in range(1, horizon + 1):

        annual_capex = (
            request.annual_capex_budget_m
        )

        annual_revenue = (
            85.0
            * (1 + request.tariff_change_pct / 100)
        )

        annual_opex = (
            45.0
            * (1 + 0.02 * year)
        )

        annual_cash = (
            annual_revenue
            - annual_opex
            - annual_capex
        )

        debt_m = max(
            0,
            debt_m - annual_cash
        )

        finance_forecast.append({
            "year": BASE_YEAR + year,
            "revenue_m": rounded(
                annual_revenue, 2
            ),
            "opex_m": rounded(
                annual_opex, 2
            ),
            "capex_m": rounded(
                annual_capex, 2
            ),
            "closing_debt_m": rounded(
                debt_m, 2
            )
        })

    assumed_equity_m = 500

    end_gearing_pct = (
        debt_m
        / (debt_m + assumed_equity_m)
        * 100
    )

    return {
        "scenario_name": request.name,
        "summary": {
            "total_capex_m": rounded(
                total_capex_m
            ),
            "annual_risk_reduction_m": rounded(
                annual_risk_reduction_m
            ),
            "npv_net_value_m": rounded(
                npv_net_value_m
            ),
            "end_gearing_pct": rounded(
                end_gearing_pct, 2
            ),
            "end_bill_to_income_pct": rounded(
                bill_to_income_pct, 2
            ),
            "end_demand_change_pct": rounded(
                demand_change_pct, 2
            ),
            "budget_available_m": rounded(
                total_budget_m
            ),
            "budget_exceeded": (
                total_capex_m > total_budget_m
            )
        },
        "interventions": results,
        "finance_forecast": finance_forecast,
        "data_source": "simulated",
        "model": (
            "Illustrative integrated asset "
            "and financial scenario"
        ),
        "limitations": [
            "Risk reduction is an illustrative proxy.",
            "Deterioration curves are not calibrated.",
            "Intervention timing is simplified.",
            "Debt modelling is illustrative.",
            "Customer demand is not hydraulically modelled.",
            "Financeability is not assessed.",
            "Regulatory allowances are synthetic."
        ]
    }


# ============================================================
# SCENARIO CATALOGUE
# ============================================================

@app.get("/api/scenarios")
def scenarios():

    return {
        "available_scenarios": [
            "Asset Deterioration",
            "Maintenance Strategy",
            "Asset Replacement",
            "Investment Optimisation",
            "Population Growth",
            "Climate Demand"
        ],
        "evaluation_endpoint": (
            "/api/scenarios/evaluate"
        ),
        "status": "illustrative models available"
    }


# ============================================================
# ASSET MANAGEMENT FRAMEWORK
# ============================================================

@app.get("/api/framework")
def framework():

    return {
        "frameworks": [
            "ISO 55000",
            "IAM Asset Management Anatomy",
            "GFMAM Asset Management Landscape"
        ],
        "principles": [
            "Value",
            "Alignment",
            "Leadership",
            "Assurance",
            "Lifecycle Management",
            "Risk-Based Decision Making",
            "Continual Improvement"
        ],
        "note": (
            "Frameworks inform platform design. "
            "No certification or regulatory "
            "compliance is implied."
        )
    }


# ============================================================
# VERCEL ENTRYPOINT
# ============================================================

# The top-level variable 'app' is the ASGI entrypoint.
# Vercel detects this FastAPI application automatically.
# ============================================================
# VIRTUAL WATER COMPANY SIMULATION API
# Version 0.6
# ============================================================

from api.simulation import WaterCompanySimulator
from pydantic import BaseModel, Field


class SimulationRunRequest(BaseModel):

    years: int = Field(
        default=10,
        ge=1,
        le=50
    )

    maintenance_multiplier: float = Field(
        default=1.0,
        ge=0,
        le=3
    )

    investment_multiplier: float = Field(
        default=1.0,
        ge=0,
        le=5
    )

    population_growth: float = Field(
        default=0.0065,
        ge=-0.05,
        le=0.10
    )


@app.get("/api/game/start")
def start_game():

    simulator = WaterCompanySimulator()

    return {
        "status": "ready",
        "mode": "open_sandbox",
        "state": simulator.get_state(),
        "history": simulator.get_history(),
        "data_source": "simulated"
    }


@app.post("/api/game/run")
def run_game(request: SimulationRunRequest):

    simulator = WaterCompanySimulator()

    results = simulator.run(
        years=request.years,
        maintenance_multiplier=(
            request.maintenance_multiplier
        ),
        investment_multiplier=(
            request.investment_multiplier
        ),
        population_growth=(
            request.population_growth
        )
    )

    return {
        "status": "completed",
        "years_simulated": request.years,
        "starting_year": 2026,
        "ending_year": simulator.state.year,
        "final_state": simulator.get_state(),
        "history": simulator.get_history(),
        "annual_results": results,
        "assumptions": request.model_dump(),
        "model": "deterministic educational simulation",
        "data_source": "simulated"
    }


@app.get("/api/game/challenges")
def game_challenges():

    return {
        "mode": "guided",
        "challenges": [
            {
                "id": "ageing_infrastructure",
                "name": "Managing Ageing Infrastructure",
                "description": (
                    "Manage asset deterioration and "
                    "investment over 25 years."
                ),
                "duration_years": 25,
                "objectives": [
                    "Control asset risk",
                    "Maintain customer satisfaction",
                    "Protect financial sustainability"
                ]
            },
            {
                "id": "investment_constraints",
                "name": "Investment Under Pressure",
                "description": (
                    "Balance reduced investment "
                    "against long-term asset risk."
                ),
                "duration_years": 10,
                "objectives": [
                    "Manage constrained budgets",
                    "Minimise deterioration",
                    "Maintain service performance"
                ]
            }
        ]
    }# ============================================================
# VIRTUAL WATER COMPANY SIMULATION API
# Version 0.6
# ============================================================

from api.simulation import WaterCompanySimulator
from pydantic import BaseModel, Field


class SimulationRunRequest(BaseModel):

    years: int = Field(
        default=10,
        ge=1,
        le=50
    )

    maintenance_multiplier: float = Field(
        default=1.0,
        ge=0,
        le=3
    )

    investment_multiplier: float = Field(
        default=1.0,
        ge=0,
        le=5
    )

    population_growth: float = Field(
        default=0.0065,
        ge=-0.05,
        le=0.10
    )


@app.get("/api/game/start")
def start_game():

    simulator = WaterCompanySimulator()

    return {
        "status": "ready",
        "mode": "open_sandbox",
        "state": simulator.get_state(),
        "history": simulator.get_history(),
        "data_source": "simulated"
    }


@app.post("/api/game/run")
def run_game(request: SimulationRunRequest):

    simulator = WaterCompanySimulator()

    results = simulator.run(
        years=request.years,
        maintenance_multiplier=(
            request.maintenance_multiplier
        ),
        investment_multiplier=(
            request.investment_multiplier
        ),
        population_growth=(
            request.population_growth
        )
    )

    return {
        "status": "completed",
        "years_simulated": request.years,
        "starting_year": 2026,
        "ending_year": simulator.state.year,
        "final_state": simulator.get_state(),
        "history": simulator.get_history(),
        "annual_results": results,
        "assumptions": request.model_dump(),
        "model": "deterministic educational simulation",
        "data_source": "simulated"
    }


@app.get("/api/game/challenges")
def game_challenges():

    return {
        "mode": "guided",
        "challenges": [
            {
                "id": "ageing_infrastructure",
                "name": "Managing Ageing Infrastructure",
                "description": (
                    "Manage asset deterioration and "
                    "investment over 25 years."
                ),
                "duration_years": 25,
                "objectives": [
                    "Control asset risk",
                    "Maintain customer satisfaction",
                    "Protect financial sustainability"
                ]
            },
            {
                "id": "investment_constraints",
                "name": "Investment Under Pressure",
                "description": (
                    "Balance reduced investment "
                    "against long-term asset risk."
                ),
                "duration_years": 10,
                "objectives": [
                    "Manage constrained budgets",
                    "Minimise deterioration",
                    "Maintain service performance"
                ]
            }
        ]
    }