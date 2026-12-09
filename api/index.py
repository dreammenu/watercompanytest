from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timezone
import random

app = FastAPI(
    title="South Weald Water Sandbox",
    version="0.2.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"]
)

ASSET_TYPES = [
    "Water Treatment Works",
    "Wastewater Treatment Works",
    "Water Pumping Station",
    "Wastewater Pumping Station",
    "Reservoir",
    "Service Reservoir"
]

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

random.seed(55000)

ASSETS = []

for i in range(141):

    location = LOCATIONS[i % len(LOCATIONS)]
    asset_type = ASSET_TYPES[i % len(ASSET_TYPES)]

    age = random.randint(1, 75)
    condition = max(
        1,
        min(5, round(1 + age / 20))
    )

    criticality = random.randint(1, 5)

    failure_probability = min(
        0.95,
        0.005 * age * condition
    )

    replacement_cost = random.randint(
        250000,
        15000000
    )

    risk_score = round(
        failure_probability * criticality,
        3
    )

    ASSETS.append({
        "id": f"SWW-{i+1:04d}",
        "name": f"{location[0]} {asset_type} {i+1}",
        "type": asset_type,
        "location": location[0],
        "latitude": location[1] + random.uniform(-0.04, 0.04),
        "longitude": location[2] + random.uniform(-0.04, 0.04),
        "age": age,
        "condition": condition,
        "criticality": criticality,
        "failure_probability": round(failure_probability, 3),
        "replacement_cost": replacement_cost,
        "risk_score": risk_score,
        "data_source": "simulated"
    })


@app.get("/")
def home():
    return {
        "company": "South Weald Water",
        "version": "0.2.0",
        "status": "running"
    }


@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "assets_loaded": len(ASSETS),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/api/company")
def company():
    return {
        "name": "South Weald Water",
        "region": "Kent and Sussex",
        "type": "Integrated Water and Wastewater",
        "asset_count": len(ASSETS),
        "data_type": "simulated"
    }


@app.get("/api/assets")
def get_assets():
    return {
        "total": len(ASSETS),
        "assets": ASSETS
    }


@app.get("/api/assets/{asset_id}")
def get_asset(asset_id: str):
    for asset in ASSETS:
        if asset["id"] == asset_id:
            return asset

    return {"error": "Asset not found"}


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

    average_condition = sum(
        asset["condition"]
        for asset in ASSETS
    ) / len(ASSETS)

    return {
        "total_assets": len(ASSETS),
        "replacement_value": total_value,
        "high_risk_assets": high_risk,
        "average_condition": round(average_condition, 2)
    }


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
        "status": "scenario catalogue available"
    }


@app.get("/api/simulate")
def simulate(
    years: int = Query(default=10, ge=1, le=50),
    investment: float = Query(default=10000000, ge=0)
):

    baseline_risk = sum(
        asset["risk_score"]
        for asset in ASSETS
    )

    deterioration = 1 + (years * 0.025)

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
        "baseline_risk": round(baseline_risk, 2),
        "future_risk": round(future_risk, 2),
        "risk_change": round(
  
