from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timezone

app = FastAPI(
    title="South Weald Water Sandbox",
    description="Virtual Water Company Asset Management API",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {
        "company": "South Weald Water",
        "platform": "Virtual Water Company",
        "version": "0.1.0",
        "status": "running"
    }

@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get("/api/company")
def company():
    return {
        "name": "South Weald Water",
        "type": "Integrated Water and Wastewater",
        "region": "Kent and Sussex",
        "country": "United Kingdom",
        "data_type": "simulated",
        "frameworks": [
            "ISO 55000",
            "IAM Asset Management Anatomy",
            "GFMAM Asset Management Landscape"
        ]
    }

@app.get("/api/assets")
def assets():
    return {
        "company": "South Weald Water",
        "assets": [],
        "total": 0,
        "message": "Asset register awaiting integration"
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
        "status": "awaiting simulation engine"
    }
