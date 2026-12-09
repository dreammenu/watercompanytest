"""
South Weald Water
Virtual Water Company Asset Management Sandbox

Version: 0.3.0

A simulated integrated water and wastewater company
operating across Kent and Sussex.

Designed for deployment using FastAPI on Vercel.

All asset data is synthetic and intended for
educational and experimental use.
"""

from datetime import datetime, timezone
import random
from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware


# ============================================================
# FASTAPI APPLICATION
# ============================================================

# IMPORTANT:
# Vercel requires a top-level application named "app".

app = FastAPI(
    title="South Weald Water Asset Management Sandbox",
    description=(
        "Virtual water and wastewater company for "
        "asset management experimentation"
    ),
    version="0.3.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"]
)


# ============================================================
# COMPANY INFORMATION
# ============================================================

COMPANY = {
    "name": "South Weald Water",
    "region": "Kent and Sussex",
    "country": "United Kingdom",
    "company_type": "Integrated Water and Wastewater",
    "simulation": True,
    "version": "0.3.0",
    "data_source": "synthetic",
    "frameworks": [
        "ISO 55000",
        "IAM Asset Management Anatomy",
        "GFMAM Asset Management Landscape"
    ]
}


# ============================================================
# GEOGRAPHIC LOCATIONS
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


# ============================================================
# ASSET TYPES
# ============================================================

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

    assets = []

    for i in range(141):

        location = LOCATIONS[i % len(LOCATIONS)]

        asset_type = ASSET_TYPES[i % len(ASSET_TYPES)]

        age = rng.randint(1, 75)

        # Illustrative condition scale:
        # 1 = Good
        # 5 = Very Poor

        condition = max(
            1,
            min(5, round(1 + age / 20))
        )

        criticality = rng.randint(1, 5)

        # Illustrative failure probability.
        # Not calibrated to actual asset failure data.

        failure_probability = min(
            0.95,
            0.005 * age * condition
        )

        replacement_cost = rng.randint(
            250000,
            15000000
        )

        risk_score = round(
            failure_probability * criticality,
            3
        )

        asset = {
            "id": f"SWW-{i + 1:04d}",
            "name": (
                f"{location[0]} "
                f"{asset_type} "
                f"{i + 1}"
            ),
            "type": asset_type,
            "location": location[0],
            "latitude": round(
                location[1] + rng.uniform(-0.04, 0.04),
                6
            ),
            "longitude": round(
                location[2] + rng.uniform(-0.04, 0.04),
                6
            ),
            "age": age,
            "condition": condition,
            "criticality": criticality,
            "failure_probability": round(
                failure_probability,
                3
            ),
            "replacement_cost": replacement_cost,
            "risk_score": risk_score,
            "data_source": "simulated"
        }

        assets.append(asset)

    return assets


ASSETS = generate_assets()


# ============================================================
# ROOT ENDPOINT
# ============================================================

@app.get("/")
def home():

    return {
        "company": COMPANY["name"],
        "platform": "Virtual Water Company",
        "version": COMPANY["version"],
        "status": "running",
        "asset_count": len(ASSETS)
    }


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/api/health")
def health():

    return {
        "status": "healthy",
        "application": "South Weald Water",
        "version": COMPANY["version"],
        "assets_loaded": len(ASSETS),
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }


# ============================================================
# COMPANY DETAILS
# ============================================================

@app.get("/api/company")
def company():

    return {
        **COMPANY,
        "asset_count": len(ASSETS)
    }


# ============================================================
# ASSET REGISTER
# ============================================================

@app.get("/api/assets")
def get_assets(
    asset_type: Optional[str] = None,
    location: Optional[str] = None
):

    filtered = ASSETS

    if asset_type:
        filtered = [
            asset for asset in filtered
            if asset["type"].lower() == asset_type.lower()
        ]

    if location:
        filtered = [
            asset for asset in filtered
            if asset["location"].lower() == location.lower()
        ]

    return {
        "company": COMPANY["name"],
        "total": len(filtered),
        "assets": filtered,
        "data_source": "simulated"
    }


# ============================================================
# INDIVIDUAL ASSET
# ============================================================

@app.get("/api/assets/{asset_id}")
def get_asset(asset_id: str):

    for asset in ASSETS:

        if asset["id"] == asset_id:
            return asset

    raise HTTPException(
        status_code=404,
        detail="Asset not found"
    )


# ============================================================
# PORTFOLIO PERFORMANCE
# ============================================================

@app.get("/api/portfolio")
def portfolio():

    total_value = sum(
        asset["replacement_cost"]
        for asset in ASSETS
    )

    high_risk = sum(
        1 for asset in ASSETS
        if asset["risk_score"] >= 1.5
    )

    medium_risk = sum(
        1 for asset in ASSETS
        if 0.6 <= asset["risk_score"] < 1.5
    )

    low_risk = sum(
        1 for asset in ASSETS
        if asset["risk_score"] < 0.6
    )

    average_condition = sum(
        asset["condition"]
        for asset in ASSETS
    ) / len(ASSETS)

    average_age = sum(
        asset["age"]
        for asset in ASSETS
    ) / len(ASSETS)

    total_risk = sum(
        asset["risk_score"]
        for asset in ASSETS
    )

    return {
        "total_assets": len(ASSETS),
        "replacement_value": total_value,
        "high_risk_assets": high_risk,
        "medium_risk_assets": medium_risk,
        "low_risk_assets": low_risk,
        "average_condition": round(
            average_condition,
            2
        ),
        "average_age": round(
            average_age,
            1
        ),
        "total_portfolio_risk": round(
            total_risk,
            2
        ),
        "data_source": "simulated"
    }


# ============================================================
# SCENARIO CATALOGUE
# ============================================================

@app.get("/api/scenarios")
def scenarios():

    return {
        "available_scenarios": [
            "Drought",
            "Asset Failure",
            "Population Growth",
            "Investment Optimisation",
            "Climate Change"
        ],
        "status": "catalogue available",
        "simulation_endpoint": "/api/simulate",
        "note": (
            "The simulation endpoint currently implements "
            "an illustrative investment and deterioration "
            "model, not all catalogue scenarios."
        )
    }


# ============================================================
# INVESTMENT SIMULATION
# ============================================================

@app.get("/api/simulate")
def simulate(
    years: int = Query(
        default=10,
        ge=1,
        le=50
    ),
    investment: float = Query(
        default=10000000,
        ge=0,
        le=1000000000000
    )
):

    baseline_risk = sum(
        asset["risk_score"]
        for asset in ASSETS
    )

    # Illustrative deterioration factor

    deterioration_factor = (
        1 + years * 0.025
    )

    # Illustrative investment benefit
    # Maximum assumed reduction = 80%

    investment_effect = min(
        0.8,
        investment / 100000000
    )

    future_risk = (
        baseline_risk
        * deterioration_factor
        * (1 - investment_effect)
    )

    risk_change = (
        future_risk - baseline_risk
    )

    risk_reduction_percent = (
        (baseline_risk - future_risk)
        / baseline_risk
        * 100
        if baseline_risk > 0
        else 0
    )

    return {
        "simulation_years": years,
        "investment": investment,
        "baseline_risk": round(
            baseline_risk,
            2
        ),
        "future_risk": round(
            future_risk,
            2
        ),
        "risk_change": round(
            risk_change,
            2
        ),
        "risk_reduction_percent": round(
            risk_reduction_percent,
            2
        ),
        "deterioration_factor": round(
            deterioration_factor,
            3
        ),
        "investment_effect": round(
            investment_effect,
            3
        ),
        "model": (
            "Illustrative deterministic "
            "investment and deterioration model"
        ),
        "data_source": "simulated",
        "warning": (
            "Results are illustrative and are not "
            "calibrated to real water utility assets."
        )
    }


# ============================================================
# FINANCIAL SUMMARY
# ============================================================

@app.get("/api/finance")
def finance():

    replacement_value = sum(
        asset["replacement_cost"]
        for asset in ASSETS
    )

    # Synthetic financial assumptions

    annual_capex = 25000000

    annual_opex = 45000000

    annual_revenue = 85000000

    annual_debt_service = 8000000

    operating_surplus = (
        annual_revenue - annual_opex
    )

    cash_after_capex_and_debt = (
        operating_surplus
        - annual_capex
        - annual_debt_service
    )

    return {
        "currency": "GBP",
        "annual_revenue": annual_revenue,
        "annual_opex": annual_opex,
        "annual_capex": annual_capex,
        "annual_debt_service": annual_debt_service,
        "operating_surplus": operating_surplus,
        "cash_after_capex_and_debt": (
            cash_after_capex_and_debt
        ),
        "asset_replacement_value": replacement_value,
        "data_source": "simulated",
        "note": (
            "Illustrative financial assumptions. "
            "Not a regulatory accounting model."
        )
    }


# ============================================================
# ASSET MANAGEMENT FRAMEWORK
# ============================================================

@app.get("/api/framework")
def framework():

    return {
        "company": COMPANY["name"],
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
        "status": "design guidance",
        "note": (
            "Framework references inform platform design. "
            "They do not imply certification or compliance."
        )
    }


# ============================================================
# APPLICATION ENTRYPOINT
# ============================================================

# The top-level variable "app" is the ASGI entrypoint
# used by Vercel.
#
# No additional handler is required for this FastAPI app.
