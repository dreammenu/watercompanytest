from datetime import datetime, timezone
from pathlib import Path

import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from .leaderboard import LeaderboardSubmission, STORE, leaderboard_status, publish_submission
from .models import ComparisonRequest, SimulationRequest
from .seed import ASSETS, CHALLENGES, COMPANY, EVENT_CATALOG, MODEL_LIMITATIONS, REQUIREMENTS, ZONES
from .simulator import compare, simulate


app = FastAPI(
    title="South Weald Water Simulator API",
    version="0.8.0",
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
        "version": "0.8.0",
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
        "zones": ZONES,
        "leaderboard": leaderboard_status(),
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
    return {
        **{key: value for key, value in found.items() if key != "condition"},
        "condition_revealed": False,
        "condition_note": "Inspect during a run to reveal synthetic true condition in the debrief.",
    }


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


@app.get("/api/leaderboard")
def leaderboard(
    challenge_id: str = Query(default="drought-2030"),
    limit: int = Query(default=25, ge=1, le=100),
):
    challenge = next((item for item in CHALLENGES if item["id"] == challenge_id), None)
    if not challenge:
        raise HTTPException(status_code=404, detail="Challenge not found")
    return {
        "challenge_id": challenge_id,
        "challenge_name": challenge["name"],
        "items": STORE.list(challenge_id, limit),
        "status": leaderboard_status(),
        "scoring": "Server-verified score out of 1,000: objectives 40%, value 30%, resilience 15%, stewardship 15%, less statutory-proxy penalties.",
    }


@app.post("/api/leaderboard/submit")
def submit_score(submission: LeaderboardSubmission):
    try:
        return publish_submission(submission)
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
        async with httpx.AsyncClient(timeout=9, headers={"User-Agent": "South-Weald-Water-Simulator/0.8"}) as client:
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
