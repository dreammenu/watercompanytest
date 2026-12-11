# South Weald Water v0.8 — complete source bundle

Each heading is an exact repository-relative path. Replace the complete file with the block beneath it.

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
      - run: python -c "from api.index import app; assert app.version == '0.8.0'"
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

## `BUILD_REPORT.md`

````markdown
# South Weald Water v0.8 build report

Build date: 11 December 2026

## Delivered

- Five guided challenges with fair-play limits.
- Five connected synthetic operating zones and functional upstream dependencies.
- Cascading failure, customer-impact and zone-capacity outputs.
- Synthetic rainfall, temperature and catchment states.
- Heatwave, cyber-outage and supply-chain events.
- Server-calculated challenge score out of 1,000 and signed 24-hour run receipt.
- Opt-in leaderboard with alias and optional organisation only.
- Redis REST persistence for production and clearly labelled memory-demo fallback.
- Five-dimension asset-management learning review.
- In-app coded-resource case study, facilitator guide and deployment guide.

## Verification completed

- `PYTHONPATH=backend pytest -q backend/tests`: **8 passed**.
- `node --check public/app.js`: passed.
- `python -m compileall -q api backend`: passed.
- `python -m json.tool vercel.json`: passed.
- Guided challenge smoke test returned timeline, environment state, five zone impacts, learning review, competitive score and signed receipt.

The available sandbox package index could not install the pinned dependencies into a fresh virtual environment. Tests therefore ran against the preinstalled compatible versions (FastAPI 0.136.3, Pydantic 2.12.5, HTTPX 0.28.1 and pytest 9.2.0). The application requirements remain pinned to the original tested deployment versions.

## Production requirement

Configure a Redis REST store and `LEADERBOARD_SIGNING_SECRET` as described in `docs/LEADERBOARD_DEPLOYMENT.md`. Without them, the interface deliberately labels the leaderboard as demo storage and entries reset with the process.

## Model boundary

This remains a synthetic decision simulator. The network is functional rather than hydraulic, geography is illustrative, requirements are learning proxies, and outputs must not be used for operational, legal, regulatory or investment decisions.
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
9. `backend/app/leaderboard.py`
10. `backend/app/seed.py`
11. `backend/app/simulator.py`
12. `backend/app/main.py`
13. `backend/requirements.txt`
14. `backend/tests/test_api.py`
15. `public/index.html`
16. `public/app.js`
17. `public/styles.css`
18. `docs/FACILITATOR_GUIDE.md`
19. `docs/CODED_RESOURCE_CASE_STUDY.md`
20. `docs/LEADERBOARD_DEPLOYMENT.md`

Do not copy the Asset Horizon benchmark zip, its database, player CSV, bytecode, launcher scripts or source files into this repository.
````

## `README.md`

````markdown
# South Weald Water — Connected Learning Simulator v0.8

A game-like learning environment for exploring how a fictional integrated water and wastewater company creates value through asset-management decisions.

## What the simulator includes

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
- Five synthetic operating zones with functional upstream dependencies, cascading failures and geographic customer impacts.
- Changing synthetic rainfall, temperature and catchment states, plus heatwave, cyber and supply-chain events.
- Five guided challenges with fair-play limits and a server-verified score out of 1,000.
- An opt-in public leaderboard using an alias and optional organisation only; no email address is collected.
- A five-dimension learning review, facilitator guide and coded-resource case study.

## Important model boundary

This is a **synthetic decision simulator**, not a calibrated operational digital twin. Company, asset, finance and customer data are fictional. Requirements are learning proxies and do not establish legal compliance. A real Environment Agency station feed is contextual only and does not calibrate asset state.

## Privacy

Simulation and local comparison do not require player identity. Public leaderboard publication is optional and stores a chosen public alias, optional organisation, challenge, score and completion time. It does not request or store email addresses. Players must actively consent before publication.

## Safe manual GitHub workflow

Use a pull request and preview deployment before release:

1. Open `https://github.dev/dreammenu/watercompanytest`.
2. Open the Source Control branch menu.
3. Create and switch to branch `develop` from the current `main`.
4. Create or replace the files listed in `MANUAL_COPY_MANIFEST.md`.
5. Commit with message `Build connected learning simulator v0.8`.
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
python -c "from api.index import app; assert app.version == '0.8.0'"
```

## Preview verification

- `/` loads the polished game interface.
- `/api/health` reports version `0.8.0`.
- `/api/assets` reports 141 assets and does not expose initial true condition.
- Guided mode can run `Drought 2030` and produces three objective results.
- Sandbox policies, weights, events and interventions affect the timeline.
- Inspection marks an asset's condition as revealed in the debrief.
- Low budgets defer unaffordable replacements.
- Re-running the same seed produces the same results.
- At least two saved scenarios can be compared.
- Timeline CSV export downloads without sending personal data.
- Guided challenge results contain a signed score receipt and can be published once.
- `/api/leaderboard` ranks server-verified challenge scores and never returns an email field.

## Public leaderboard deployment

The app runs locally with clearly labelled in-memory demo storage. For a durable public board, configure an Upstash Redis/Vercel KV-compatible REST store and a signing secret:

```text
KV_REST_API_URL=https://...
KV_REST_API_TOKEN=...
LEADERBOARD_SIGNING_SECRET=<at least 32 random characters>
```

The alternative `UPSTASH_REDIS_REST_URL` and `UPSTASH_REDIS_REST_TOKEN` names are also supported. Never expose these variables to browser JavaScript. See `docs/LEADERBOARD_DEPLOYMENT.md` for setup, privacy and operations.

## Training use

- `docs/FACILITATOR_GUIDE.md` provides a 60–90 minute team exercise.
- `docs/CODED_RESOURCE_CASE_STUDY.md` explains the working-practice case study, architecture, evidence and limitations.
- The in-app Learn view connects stakeholder value, information, risk, lifecycle choices and measured outcomes. It supports learning; it is not an ISO 55001 assessment or certification tool.
````

## `api/index.py`

````python
"""Vercel ASGI entry point for South Weald Water v0.8."""
from backend.app.main import app

__all__ = ["app"]
````

## `backend/app/__init__.py`

````python

````

## `backend/app/leaderboard.py`

````python
"""Privacy-conscious, server-verified leaderboard support.

The production store uses an Upstash/Vercel KV-compatible Redis REST API. Local
runs use a process-memory store and clearly identify themselves as demo mode.
"""
from __future__ import annotations

import base64
from datetime import datetime, timedelta, timezone
import hashlib
import hmac
import json
import os
import secrets
import threading
from typing import Any

import httpx
from pydantic import BaseModel, Field, field_validator


class LeaderboardSubmission(BaseModel):
    display_name: str = Field(min_length=2, max_length=30)
    organisation: str = Field(default="", max_length=50)
    receipt: str = Field(min_length=20)
    public_consent: bool

    @field_validator("display_name", "organisation")
    @classmethod
    def clean_public_text(cls, value: str) -> str:
        value = " ".join(value.strip().split())
        if any(char in value for char in "<>\n\r\t"):
            raise ValueError("Public profile fields cannot contain markup or control characters")
        if "@" in value:
            raise ValueError("Do not use an email address on the public leaderboard")
        return value


class LeaderboardStore:
    def __init__(self) -> None:
        self.url = (
            os.getenv("KV_REST_API_URL")
            or os.getenv("UPSTASH_REDIS_REST_URL")
            or ""
        ).rstrip("/")
        self.token = os.getenv("KV_REST_API_TOKEN") or os.getenv("UPSTASH_REDIS_REST_TOKEN") or ""
        self._entries: dict[str, list[dict[str, Any]]] = {}
        self._nonces: set[str] = set()
        self._lock = threading.Lock()

    @property
    def persistent(self) -> bool:
        return bool(self.url and self.token)

    @property
    def mode(self) -> str:
        return "public-persistent" if self.persistent else "memory-demo"

    def _command(self, *parts: Any) -> Any:
        response = httpx.post(
            self.url,
            headers={"Authorization": f"Bearer {self.token}"},
            json=list(parts),
            timeout=8,
        )
        response.raise_for_status()
        return response.json().get("result")

    @staticmethod
    def _board_key(challenge_id: str) -> str:
        return f"sww:v08:leaderboard:{challenge_id}"

    def add(self, entry: dict[str, Any]) -> bool:
        challenge_id = entry["challenge_id"]
        nonce = entry["run_id"]
        if self.persistent:
            claimed = self._command("SET", f"sww:v08:run:{nonce}", "1", "NX", "EX", 172800)
            if claimed != "OK":
                return False
            member = json.dumps(entry, separators=(",", ":"), sort_keys=True)
            self._command("ZADD", self._board_key(challenge_id), entry["score"], member)
            return True

        with self._lock:
            if nonce in self._nonces:
                return False
            self._nonces.add(nonce)
            self._entries.setdefault(challenge_id, []).append(entry)
            return True

    def list(self, challenge_id: str, limit: int = 50) -> list[dict[str, Any]]:
        if self.persistent:
            raw = self._command("ZREVRANGE", self._board_key(challenge_id), 0, limit - 1, "WITHSCORES") or []
            rows = []
            for index in range(0, len(raw), 2):
                try:
                    item = json.loads(raw[index])
                    item["score"] = int(float(raw[index + 1]))
                    rows.append(item)
                except (ValueError, TypeError, IndexError, json.JSONDecodeError):
                    continue
        else:
            with self._lock:
                rows = sorted(
                    self._entries.get(challenge_id, []),
                    key=lambda item: (-item["score"], item["completed_at"], item["display_name"].lower()),
                )[:limit]
        return [{**item, "rank": index + 1} for index, item in enumerate(rows)]


STORE = LeaderboardStore()


def _secret() -> bytes:
    configured = os.getenv("LEADERBOARD_SIGNING_SECRET", "")
    # A stable demo key makes local/test receipts work across dev reloads. Production
    # readiness is reported separately and requires an explicit secret plus Redis.
    return (configured or "south-weald-water-local-demo-key-not-for-production").encode("utf-8")


def production_ready() -> bool:
    return STORE.persistent and bool(os.getenv("LEADERBOARD_SIGNING_SECRET"))


def leaderboard_status() -> dict[str, Any]:
    return {
        "mode": STORE.mode,
        "production_ready": production_ready(),
        "privacy": "Public alias and optional organisation only. No email address is requested or stored.",
        "retention": "Production entries remain until the board owner removes them from the configured store.",
    }


def create_receipt(challenge_id: str, challenge_name: str, score: int, breakdown: dict[str, Any]) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "challenge_id": challenge_id,
        "challenge_name": challenge_name,
        "score": int(score),
        "breakdown": breakdown,
        "run_id": secrets.token_urlsafe(12),
        "issued_at": now.isoformat(),
        "expires_at": (now + timedelta(hours=24)).isoformat(),
    }
    encoded = base64.urlsafe_b64encode(json.dumps(payload, separators=(",", ":"), sort_keys=True).encode()).decode().rstrip("=")
    signature = hmac.new(_secret(), encoded.encode(), hashlib.sha256).hexdigest()
    return f"{encoded}.{signature}"


def verify_receipt(receipt: str) -> dict[str, Any]:
    try:
        encoded, provided = receipt.rsplit(".", 1)
        expected = hmac.new(_secret(), encoded.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected, provided):
            raise ValueError("Invalid score receipt")
        padded = encoded + "=" * (-len(encoded) % 4)
        payload = json.loads(base64.urlsafe_b64decode(padded).decode())
        expiry = datetime.fromisoformat(payload["expires_at"])
        if datetime.now(timezone.utc) > expiry:
            raise ValueError("Score receipt has expired")
        if not 0 <= int(payload["score"]) <= 1000:
            raise ValueError("Score receipt is outside the valid range")
        return payload
    except (KeyError, ValueError, TypeError, json.JSONDecodeError) as exc:
        raise ValueError(str(exc) or "Invalid score receipt") from exc


def publish_submission(submission: LeaderboardSubmission) -> dict[str, Any]:
    if not submission.public_consent:
        raise ValueError("Public leaderboard consent is required")
    payload = verify_receipt(submission.receipt)
    entry = {
        "display_name": submission.display_name,
        "organisation": submission.organisation,
        "challenge_id": payload["challenge_id"],
        "challenge_name": payload["challenge_name"],
        "score": payload["score"],
        "breakdown": payload["breakdown"],
        "run_id": payload["run_id"],
        "completed_at": payload["issued_at"],
    }
    if not STORE.add(entry):
        raise ValueError("This completed run has already been published")
    rows = STORE.list(entry["challenge_id"], 100)
    published = next(item for item in rows if item["run_id"] == entry["run_id"])
    return {"entry": published, "status": leaderboard_status(), "player_count": len(rows)}
````

## `backend/app/main.py`

````python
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
````

## `backend/app/models.py`

````python
from typing import Literal

from pydantic import BaseModel, Field


ActionType = Literal["inspect", "maintain", "refurbish", "replace"]
EventType = Literal[
    "drought", "flood", "heatwave", "energy_shock", "major_failure",
    "financial_shock", "cyber_outage", "supply_chain",
]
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
    "reservoir": {"label": "Reservoir", "count": 5, "life": 100, "cost": 95.0, "criticality": 5, "system": "water", "tier": 1},
    "water_treatment": {"label": "Water treatment works", "count": 8, "life": 60, "cost": 48.0, "criticality": 5, "system": "water", "tier": 2},
    "wastewater_treatment": {"label": "Wastewater treatment works", "count": 10, "life": 55, "cost": 42.0, "criticality": 5, "system": "wastewater", "tier": 3},
    "water_pumping": {"label": "Water pumping station", "count": 18, "life": 35, "cost": 4.8, "criticality": 4, "system": "water", "tier": 3},
    "wastewater_pumping": {"label": "Wastewater pumping station", "count": 20, "life": 30, "cost": 3.9, "criticality": 4, "system": "wastewater", "tier": 2},
    "service_reservoir": {"label": "Service reservoir", "count": 12, "life": 70, "cost": 12.5, "criticality": 4, "system": "water", "tier": 4},
    "water_main": {"label": "Water main segment", "count": 28, "life": 80, "cost": 1.25, "criticality": 3, "system": "water", "tier": 5},
    "sewer": {"label": "Sewer segment", "count": 28, "life": 90, "cost": 1.45, "criticality": 3, "system": "wastewater", "tier": 1},
    "storm_overflow": {"label": "Storm overflow", "count": 12, "life": 45, "cost": 2.2, "criticality": 5, "system": "wastewater", "tier": 2},
}

ZONES = [
    {"id": "north-downs", "name": "North Downs", "population_share": 0.20, "x": 0.55, "y": 51.28},
    {"id": "weald", "name": "High Weald", "population_share": 0.17, "x": 0.32, "y": 51.06},
    {"id": "medway", "name": "Medway", "population_share": 0.25, "x": 0.62, "y": 51.18},
    {"id": "coastal-east", "name": "Coastal East", "population_share": 0.19, "x": 1.08, "y": 51.02},
    {"id": "coastal-south", "name": "Coastal South", "population_share": 0.19, "x": 0.68, "y": 50.86},
]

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
            zone = ZONES[(index - 1) % len(ZONES)]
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
                "network_tier": spec["tier"],
                "zone_id": zone["id"],
                "zone_name": zone["name"],
                "customer_connections": round(505_000 * zone["population_share"] / max(spec["count"] / len(ZONES), 1)),
                "dependency_ids": [],
                "replacement_cost_m": round(replacement, 3),
                "base_opex_m": round(replacement * rng.uniform(0.012, 0.045), 3),
                "consequence_cost_m": round(consequence, 3),
                "failure_probability": round(pof, 4),
                "uncertainty": round(rng.uniform(0.08, 0.32), 2),
                "x": round(zone["x"] + rng.uniform(-0.11, 0.11), 5),
                "y": round(zone["y"] + rng.uniform(-0.07, 0.07), 5),
                "source_type": "simulated",
            })
            index += 1
    # Connect each asset to the nearest logical upstream tier in its operating
    # zone. These are synthetic functional dependencies, not a GIS hydraulic model.
    for asset in assets:
        if asset["system"] == "water":
            upstream_type = {
                "water_treatment": "reservoir", "water_pumping": "water_treatment",
                "service_reservoir": "water_pumping", "water_main": "service_reservoir",
            }.get(asset["asset_type"])
        else:
            upstream_type = {
                "wastewater_pumping": "sewer", "storm_overflow": "sewer",
                "wastewater_treatment": "wastewater_pumping",
            }.get(asset["asset_type"])
        if upstream_type:
            candidates = [
                item for item in assets
                if item["asset_type"] == upstream_type and item["zone_id"] == asset["zone_id"]
            ] or [item for item in assets if item["asset_type"] == upstream_type]
            if candidates:
                upstream = min(candidates, key=lambda item: abs(item["x"] - asset["x"]) + abs(item["y"] - asset["y"]))
                asset["dependency_ids"] = [upstream["id"]]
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
    {"id": "heatwave", "name": "Heatwave and peak demand", "effect": "Raises demand, water temperatures and treatment and pumping stress."},
    {"id": "cyber_outage", "name": "Operational technology outage", "effect": "Temporarily reduces visibility and availability at pumping and treatment assets."},
    {"id": "supply_chain", "name": "Supply-chain disruption", "effect": "Inflates major intervention costs and makes difficult deferral choices more likely."},
]

CHALLENGES = [
    {
        "id": "drought-2030",
        "name": "Drought 2030",
        "brief": "Maintain supply and affordability through a severe drought while protecting statutory proxies.",
        "horizon_years": 6,
        "difficulty": "Intermediate",
        "rules": {"capex_max_m": 105, "maintenance_max_m": 45, "tariff_max_pct": 2.0, "intervention_max": 18},
        "policy_defaults": {"annual_capex_budget_m": 95, "annual_maintenance_budget_m": 38, "compliance_budget_m": 14, "resilience_budget_pct": 18, "inspection_coverage_pct": 24, "demand_management_pct": 8},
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
        "difficulty": "Advanced",
        "rules": {"capex_max_m": 110, "maintenance_max_m": 48, "tariff_max_pct": 1.5, "intervention_max": 20},
        "policy_defaults": {"annual_capex_budget_m": 100, "annual_maintenance_budget_m": 42, "compliance_budget_m": 18, "resilience_budget_pct": 20, "inspection_coverage_pct": 25, "environmental_priority_pct": 60},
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
        "difficulty": "Advanced",
        "rules": {"capex_max_m": 78, "maintenance_max_m": 32, "tariff_max_pct": 1.0, "intervention_max": 14},
        "policy_defaults": {"annual_capex_budget_m": 72, "annual_maintenance_budget_m": 29, "compliance_budget_m": 12, "resilience_budget_pct": 10, "inspection_coverage_pct": 16},
        "events": [{"event_type": "energy_shock", "year": 2, "severity": 1.3}, {"event_type": "financial_shock", "year": 4, "severity": 1.4}],
        "objectives": [
            {"metric": "gearing_pct", "operator": "<=", "target": 75, "label": "Gearing ≤ 75%"},
            {"metric": "service_score", "operator": ">=", "target": 70, "label": "Service score ≥ 70"},
            {"metric": "deferred_interventions", "operator": "<=", "target": 4, "label": "Deferred interventions ≤ 4"},
        ],
    },
    {
        "id": "cascade-at-medway",
        "name": "Cascade at Medway",
        "brief": "Protect connected services when a critical upstream failure propagates through the Medway zone.",
        "horizon_years": 6,
        "difficulty": "Expert",
        "rules": {"capex_max_m": 92, "maintenance_max_m": 40, "tariff_max_pct": 1.5, "intervention_max": 16},
        "policy_defaults": {"annual_capex_budget_m": 88, "annual_maintenance_budget_m": 36, "compliance_budget_m": 15, "resilience_budget_pct": 24, "inspection_coverage_pct": 30},
        "events": [{"event_type": "cyber_outage", "year": 2, "severity": 1.1}, {"event_type": "major_failure", "year": 3, "severity": 1.4}],
        "objectives": [
            {"metric": "customers_affected", "operator": "<=", "target": 70000, "label": "Customers affected ≤ 70,000"},
            {"metric": "cascade_failures", "operator": "<=", "target": 2, "label": "Cascading failures ≤ 2"},
            {"metric": "service_score", "operator": ">=", "target": 72, "label": "Service score ≥ 72"},
        ],
    },
    {
        "id": "climate-whiplash",
        "name": "Climate Whiplash",
        "brief": "Navigate drought, heat and flooding while balancing adaptive capacity, affordability and river outcomes.",
        "horizon_years": 9,
        "difficulty": "Expert",
        "rules": {"capex_max_m": 115, "maintenance_max_m": 46, "tariff_max_pct": 1.75, "intervention_max": 22},
        "policy_defaults": {"annual_capex_budget_m": 108, "annual_maintenance_budget_m": 42, "compliance_budget_m": 17, "resilience_budget_pct": 28, "inspection_coverage_pct": 28, "demand_management_pct": 10},
        "events": [
            {"event_type": "drought", "year": 2, "severity": 1.25},
            {"event_type": "heatwave", "year": 3, "severity": 1.35},
            {"event_type": "flood", "year": 6, "severity": 1.45},
            {"event_type": "supply_chain", "year": 7, "severity": 1.1},
        ],
        "objectives": [
            {"metric": "environment_score", "operator": ">=", "target": 72, "label": "Environment score ≥ 72"},
            {"metric": "water_availability_pct", "operator": ">=", "target": 94, "label": "Water availability ≥ 94%"},
            {"metric": "bill_to_income_pct", "operator": "<=", "target": 2.5, "label": "Bill-to-income ≤ 2.5%"},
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

from .leaderboard import create_receipt
from .models import EventSelection, SimulationRequest
from .seed import ASSETS, BASELINE, CHALLENGES, MODEL_LIMITATIONS, REQUIREMENTS, ZONES, base_probability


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
        "network_tier": asset["network_tier"], "zone_id": asset["zone_id"], "zone_name": asset["zone_name"],
        "customer_connections": asset["customer_connections"], "dependency_ids": asset["dependency_ids"],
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
    if challenge:
        rules = challenge.get("rules", {})
        if req.policies.annual_capex_budget_m > rules.get("capex_max_m", 500):
            raise ValueError(f"Guided challenge CAPEX limit is £{rules['capex_max_m']}m per year")
        if req.policies.annual_maintenance_budget_m > rules.get("maintenance_max_m", 250):
            raise ValueError(f"Guided challenge maintenance limit is £{rules['maintenance_max_m']}m per year")
        if req.policies.tariff_change_pct_pa > rules.get("tariff_max_pct", 20):
            raise ValueError(f"Guided challenge tariff limit is {rules['tariff_max_pct']}% per year")
        if len(req.interventions) > rules.get("intervention_max", 999):
            raise ValueError(f"Guided challenge permits at most {rules['intervention_max']} planned interventions")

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
    failed_previous: set[str] = set()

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
        heat_stress = severity.get("heatwave", 0) * (1 - resilience * 0.6)
        drought_stress += heat_stress * 0.45
        energy_stress = severity.get("energy_shock", 0)
        finance_stress = severity.get("financial_shock", 0)
        cyber_stress = severity.get("cyber_outage", 0) * (1 - resilience * 0.7)
        supply_chain_stress = severity.get("supply_chain", 0)
        forced_failure = "major_failure" in event_types

        rainfall_index = max(18, min(180, 100 - drought_stress * 38 + flood_stress * 52 + rng.uniform(-10, 10)))
        temperature_anomaly = round(0.7 + heat_stress * 2.4 + drought_stress * 0.55 + rng.uniform(-0.35, 0.35), 1)
        catchment_level = max(20, min(100, 78 - drought_stress * 24 + flood_stress * 13 + rng.uniform(-4, 4)))
        environment_state = {
            "rainfall_index": round(rainfall_index, 1),
            "temperature_anomaly_c": temperature_anomaly,
            "catchment_level_pct": round(catchment_level, 1),
            "headline": "Flood response" if flood_stress > 0.4 else "Heat and demand stress" if heat_stress > 0.4 else "Drought pressure" if drought_stress > 0.4 else "Seasonal variability",
        }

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
            if rule["budget"] == "capex":
                cost *= 1 + 0.28 * supply_chain_stress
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
        cascade_failures = 0
        customers_affected = 0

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
            dependency_stress = sum(1 for dependency in asset["dependency_ids"] if dependency in failed_previous)
            pof *= 1 + 0.42 * dependency_stress
            if asset["asset_type"] in {"water_treatment", "wastewater_treatment", "water_pumping", "wastewater_pumping"}:
                pof *= 1 + 0.22 * cyber_stress
            asset["failure_probability"] = min(0.95, pof)

        if forced_failure:
            target = max(assets, key=lambda a: a["criticality"] * a["failure_probability"])
            target["failure_probability"] = 1.0

        failed_now: set[str] = set()
        for asset in sorted(assets, key=lambda item: item["network_tier"]):
            dependency_failures = [item for item in asset["dependency_ids"] if item in failed_now]
            effective_probability = min(0.98, asset["failure_probability"] * (1 + 0.75 * len(dependency_failures)))
            if rng.random() < effective_probability:
                asset["failed_this_year"] = True
                failed_now.add(asset["id"])
                if dependency_failures:
                    cascade_failures += 1
                asset["condition"] = min(5.0, asset["condition"] + 0.42)
                response = policies.failure_response
                response_cost = {"emergency_repair": 1.35, "isolate_and_reroute": 1.0, "defer_noncritical": 0.55}[response]
                interruption_factor = {"emergency_repair": 0.65, "isolate_and_reroute": 1.0, "defer_noncritical": 1.65}[response]
                repair = max(0.01, asset["replacement_cost_m"] * (0.025 + 0.012 * asset["criticality"]) * response_cost)
                unplanned_opex += repair
                interruptions += asset["criticality"] * (0.35 if asset["system"] == "wastewater" else 0.95) * interruption_factor
                affected = round(asset["customer_connections"] * (0.12 + asset["criticality"] * 0.06) * interruption_factor)
                if dependency_failures:
                    affected = round(affected * 1.55)
                customers_affected += affected
                if asset["system"] == "wastewater":
                    wastewater_failures += 1
                    if rng.random() < 0.28 + 0.08 * flood_stress:
                        pollution_incidents += 1
                elif asset["asset_type"] in {"water_treatment", "reservoir"} and rng.random() < 0.18:
                    water_quality_events += 1
                failures.append({"asset_id": asset["id"], "asset_name": asset["name"], "system": asset["system"], "zone_name": asset["zone_name"], "repair_cost_m": round(repair, 3), "criticality": asset["criticality"], "response": response, "customers_affected": affected, "cascade": bool(dependency_failures), "failed_dependencies": dependency_failures})

        failed_previous = failed_now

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
        zone_impacts = []
        for zone in ZONES:
            zone_failures = [item for item in failures if by_id[item["asset_id"]]["zone_id"] == zone["id"]]
            water_weight = sum(item["criticality"] for item in zone_failures if item["system"] == "water")
            wastewater_weight = sum(item["criticality"] for item in zone_failures if item["system"] == "wastewater")
            zone_impacts.append({
                "zone_id": zone["id"], "zone_name": zone["name"],
                "water_availability_pct": round(max(55, 100 - water_weight * 2.1 - drought_stress * 3.5 - cyber_stress * 1.5), 1),
                "wastewater_capacity_pct": round(max(55, 100 - wastewater_weight * 2.0 - flood_stress * 4.0 - cyber_stress * 1.2), 1),
                "customers_at_risk": sum(item["customers_affected"] for item in zone_failures),
                "failed_assets": len(zone_failures),
            })
        water_availability = round(sum(item["water_availability_pct"] * zone["population_share"] for item, zone in zip(zone_impacts, ZONES)), 1)
        wastewater_capacity = round(sum(item["wastewater_capacity_pct"] * zone["population_share"] for item, zone in zip(zone_impacts, ZONES)), 1)

        service_score = max(0, min(100, 100 - interruptions * 1.8 - water_quality_events * 7 - customers_affected / 28000))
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
            "customers_affected": customers_affected,
            "cascade_failures": cascade_failures,
            "water_availability_pct": water_availability,
            "wastewater_capacity_pct": wastewater_capacity,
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
            "environment_state": environment_state, "zone_impacts": zone_impacts,
        })

    final = timeline[-1]
    objectives = challenge["objectives"] if challenge else []
    objective_results = []
    for objective in objectives:
        value = final["metrics"][objective["metric"]]
        objective_results.append({**objective, "value": value, "passed": _metric_pass(value, objective["operator"], objective["target"])})
    challenge_score = round(sum(item["passed"] for item in objective_results) / len(objective_results) * 100, 1) if objective_results else None

    completed_actions = [item for item in decision_log if item["status"] == "completed"]
    action_types = {item["action"] for item in completed_actions}
    inspected_count = sum(1 for asset in assets if asset.get("inspected"))
    learning_review = [
        {
            "id": "line-of-sight", "label": "Line of sight", "score": round(challenge_score if challenge_score is not None else final["value_score"]),
            "evidence": f"{sum(item['passed'] for item in objective_results)} of {len(objective_results)} challenge objectives achieved." if objective_results else "Value weights were translated into measurable service, customer, environment, finance and compliance outcomes.",
            "next_step": "Explain which stakeholder outcome governed the hardest trade-off.",
        },
        {
            "id": "information", "label": "Information and uncertainty", "score": round(min(100, inspected_count / len(assets) * 260)),
            "evidence": f"Condition uncertainty was reduced for {inspected_count} of {len(assets)} assets.",
            "next_step": "Compare the cost of information with the decisions it changed; inspection is not repair.",
        },
        {
            "id": "lifecycle", "label": "Lifecycle decision-making", "score": round(min(100, len(action_types) * 18 + len(completed_actions) * 2.5)),
            "evidence": f"{len(completed_actions)} interventions used {len(action_types)} distinct lifecycle action types.",
            "next_step": "Test whether the programme balances near-term maintenance with long-term renewal.",
        },
        {
            "id": "risk", "label": "Risk and resilience", "score": round(max(0, min(100, 100 - cumulative_failures * 2.1 - cumulative_deferred * 1.4 + policies.resilience_budget_pct * 0.6))),
            "evidence": f"The run produced {cumulative_failures} failures, including {sum(row['metrics']['cascade_failures'] for row in timeline)} cascading failures, and {cumulative_deferred} deferrals.",
            "next_step": "Identify single points of dependency and compare prevention with response capacity.",
        },
        {
            "id": "value", "label": "Value realisation", "score": round(final["value_score"]),
            "evidence": f"The final multi-capital value score was {final['value_score']} with {final['metrics']['statutory_breaches']} statutory proxy breaches.",
            "next_step": "Review whether an improved headline score displaced value for another stakeholder.",
        },
    ]

    objective_component = challenge_score or 0
    resilience_component = max(0, min(100, 100 - cumulative_failures * 2.2 - cumulative_deferred * 1.2 - final["metrics"]["customers_affected"] / 3500))
    stewardship_component = (final["metrics"]["environment_score"] + final["compliance_score"]) / 2
    score_breakdown = {
        "objectives": round(objective_component, 1), "value": final["value_score"],
        "resilience": round(resilience_component, 1), "stewardship": round(stewardship_component, 1),
    }
    leaderboard_score = round(max(0, min(1000,
        objective_component * 4 + final["value_score"] * 3 + resilience_component * 1.5 + stewardship_component * 1.5
        - final["metrics"]["statutory_breaches"] * 50
    )))
    receipt = create_receipt(challenge["id"], challenge["name"], leaderboard_score, score_breakdown) if challenge else None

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
            "customers_affected": sum(row["metrics"]["customers_affected"] for row in timeline),
            "cascade_failures": sum(row["metrics"]["cascade_failures"] for row in timeline),
            "final_water_availability_pct": final["metrics"]["water_availability_pct"],
        },
        "competitive": {"eligible": bool(challenge), "score": leaderboard_score if challenge else None, "maximum": 1000, "breakdown": score_breakdown, "receipt": receipt},
        "learning_review": learning_review,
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
    assert health["version"] == "0.8.0"
    config = client.get("/api/config").json()
    assert config["asset_count"] == 141
    assert len(config["challenges"]) == 5
    assert len(config["zones"]) == 5
    assert "leaderboard" in config
    assets = client.get("/api/assets").json()
    assert assets["count"] == 141
    assert "condition" not in assets["items"][0]
    assert "estimated_condition" in assets["items"][0]
    assert any(item["dependency_ids"] for item in assets["items"])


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
    assert body["competitive"]["eligible"] is True
    assert 0 <= body["competitive"]["score"] <= 1000
    assert body["competitive"]["receipt"]
    assert len(body["learning_review"]) == 5
    assert all("zone_impacts" in year and "environment_state" in year for year in body["timeline"])


def test_scenario_comparison():
    a = sandbox_payload("Maintain", 1)
    b = sandbox_payload("Replace", 2)
    b["interventions"] = [{"asset_id": "SWW-0001", "action": "replace", "year": 1, "priority": 5}]
    result = client.post("/api/compare", json={"scenarios": [a, b]})
    assert result.status_code == 200
    body = result.json()
    assert len(body["items"]) == 2
    assert body["winner"] in {"Maintain", "Replace"}


def test_guided_fair_play_limits():
    payload = sandbox_payload("Too much budget")
    payload.update({"mode": "guided", "challenge_id": "finance-squeeze", "horizon_years": 7})
    payload["policies"]["annual_capex_budget_m"] = 200
    result = client.post("/api/simulate", json=payload)
    assert result.status_code == 422
    assert "CAPEX limit" in result.text


def test_verified_leaderboard_submission_has_no_email_field():
    payload = sandbox_payload("Public challenge", 777)
    payload.update({"mode": "guided", "challenge_id": "drought-2030", "horizon_years": 6})
    run = client.post("/api/simulate", json=payload)
    assert run.status_code == 200
    receipt = run.json()["competitive"]["receipt"]
    published = client.post("/api/leaderboard/submit", json={
        "display_name": "Network Navigator",
        "organisation": "Training Team",
        "receipt": receipt,
        "public_consent": True,
    })
    assert published.status_code == 200
    assert published.json()["entry"]["rank"] >= 1
    board = client.get("/api/leaderboard", params={"challenge_id": "drought-2030"})
    assert board.status_code == 200
    assert any(item["display_name"] == "Network Navigator" for item in board.json()["items"])
    assert all("email" not in item for item in board.json()["items"])


def test_public_alias_rejects_email_addresses():
    payload = sandbox_payload("Private challenge", 778)
    payload.update({"mode": "guided", "challenge_id": "drought-2030", "horizon_years": 6})
    receipt = client.post("/api/simulate", json=payload).json()["competitive"]["receipt"]
    result = client.post("/api/leaderboard/submit", json={
        "display_name": "person@example.com", "organisation": "", "receipt": receipt, "public_consent": True,
    })
    assert result.status_code == 422
````

## `docs/CODED_RESOURCE_CASE_STUDY.md`

````markdown
# Case study: using a coded resource to improve asset-management practice

## Executive summary

South Weald Water turns a static explanation of asset-management trade-offs into an inspectable, repeatable decision laboratory. It combines a synthetic asset portfolio, functional dependencies, uncertain condition, constrained budgets, events, stakeholder outcomes, guided learning and a privacy-conscious leaderboard.

The resource demonstrates a practical working pattern: **make the decision logic executable, make the assumptions visible, and use the output to improve a multidisciplinary conversation**. It is not a substitute for professional judgement or a live digital twin.

## Working-practice problem

Traditional workshops often rely on slides, spreadsheets and verbal scenarios. These are useful, but consequences can be slow to calculate, assumptions can remain hidden, and two teams may unknowingly discuss different baselines. A coded resource can make the baseline, rules and calculations consistent while preserving room for judgement.

## Intervention

The simulator provides:

- 141 fictional water and wastewater assets across five synthetic operating zones.
- Functional upstream dependencies and cascading-failure effects.
- Estimated versus hidden synthetic true condition, with inspection reducing uncertainty.
- Maintenance, refurbishment, replacement and response choices under annual budget limits.
- Reproducible random seeds and scripted drought, flood, heat, cyber, energy, finance and supply-chain events.
- Service, customer, environmental, finance and compliance value dimensions.
- Guided objectives, a five-dimension learning review and a server-verified score.
- Opt-in public comparison using an alias and optional organisation only.

## How code changes the work

### 1. A shared executable baseline

Every team using the same version, challenge and seed starts from the same assumptions. Disagreement can focus on decisions or model design rather than spreadsheet drift.

### 2. Rapid option testing

Teams can alter policies or programmes, replay the horizon and compare consequences. The code makes feedback fast enough to support iteration during a workshop.

### 3. Inspectable trade-offs

The annual log shows completed and deferred interventions, shocks, failures, customer impacts, zone capacity, cost and requirement status. This creates an evidence trail for the debrief.

### 4. Model governance as a learning activity

A public score is useful only if participants can understand and challenge its composition. The 1,000-point formula is therefore displayed in the interface and documentation. Finding an exploit is evidence that the model needs improvement, not that the participant has failed.

## Architecture

- **Browser UI:** plain HTML, CSS and JavaScript; no client framework or build step.
- **API:** FastAPI and Pydantic models.
- **Simulation:** deterministic Python engine using a user-visible random seed.
- **Public board:** HMAC-signed run receipts and Redis REST sorted sets; process-memory fallback for local demonstration.
- **Deployment:** Vercel Python function plus static assets.
- **Quality:** Python API tests, deterministic simulation checks and JavaScript syntax validation.

## Asset-management learning alignment

The resource uses broad asset-management concepts: stakeholder value, line of sight, lifecycle decision-making, information and uncertainty, risk and opportunity, and continual improvement. The in-app learning review provides evidence and reflection prompts across these dimensions.

This is educational alignment only. It does not reproduce an organisation's management system, establish conformity with ISO 55001, or provide legal or regulatory assurance.

## Privacy and ethics by design

- Playing and comparing scenarios locally requires no identity.
- Public publication is optional and requires active consent.
- The board requests an alias and optional organisation, not an email address.
- Score receipts are generated by the server and expire after 24 hours.
- A completed run can be published once.
- Live operational, customer and employee data are out of scope.

## Measures for a pilot

Collect evidence before claiming impact:

1. Time required for a team to reach and explain a strategy.
2. Number of explicit assumptions recorded and challenged.
3. Number of cross-discipline trade-offs identified.
4. Change in a short pre/post confidence rating for explaining lifecycle, uncertainty and dependency risk.
5. Quality of debrief evidence, assessed with a simple rubric.
6. Model defects or scoring exploits found and resolved.
7. Reuse: number of sessions, facilitators and improvement contributions.

Avoid using leaderboard rank as a measure of employee capability.

## Limitations

- The network is functional, not hydraulic or geospatially calibrated.
- Asset deterioration, failure and consequences are synthetic.
- Financial and requirement metrics are learning proxies.
- Event interactions simplify real operational response.
- A ranking compresses a complex strategy into a score and must be read with the breakdown and debrief.

## Reusable pattern for other work

1. Choose a bounded decision with clear participants and outcomes.
2. Encode a transparent baseline and explicit model boundary.
3. Separate facts, assumptions, parameters and calculated outputs.
4. Make scenarios reproducible and comparisons inspectable.
5. Add tests around consequential rules.
6. Pilot with users, capture model defects and iterate.
7. Publish the method, not just the interface, so colleagues can adapt it safely.
````

## `docs/FACILITATOR_GUIDE.md`

````markdown
# South Weald Water facilitator guide

## Purpose

Use the simulator as a 60–90 minute decision exercise for asset-management, engineering, operations, finance, environmental and digital teams. The aim is not to find a single optimum. It is to make assumptions, dependencies, trade-offs and evidence visible enough to discuss.

The company, assets, requirements and outcomes are synthetic. This is not a calibrated digital twin, compliance assessment or investment recommendation.

## Learning outcomes

Participants should be able to:

1. Connect stakeholder value and organisational objectives to asset decisions.
2. Distinguish information improvement from physical risk reduction.
3. Explain how upstream dependencies can amplify service and environmental consequences.
4. Balance lifecycle cost, risk, resilience, affordability and statutory guardrails.
5. Use reproducible coded evidence to compare options and improve a decision conversation.

## Recommended 75-minute session

| Time | Activity | Facilitator prompt |
|---|---|---|
| 0–10 min | Boundary and briefing | What is synthetic? What would need calibration before real use? |
| 10–20 min | Inspect the world | Where are the single points of dependency and the biggest uncertainties? |
| 20–40 min | Teams play one guided challenge | Which objective governs the hardest choice? What will you deliberately not fund? |
| 40–50 min | Publish scores | Does the ranking reflect good stewardship, or only the chosen scoring model? |
| 50–65 min | Compare results and learning reviews | Which differences came from policy, portfolio, event exposure or random seed? |
| 65–75 min | Transfer to work | What real decision could benefit from an inspectable coded resource? |

## Team setup

- Use groups of 3–5 with mixed disciplines.
- Give every group the same challenge and random seed for comparability.
- Assign roles: asset manager, operations lead, finance lead, customer/environment advocate and observer.
- Ask each group to record one assumption, one deferred action and one expected unintended consequence before running.

## Suggested challenges

- **Drought 2030:** accessible introduction to service, affordability and demand.
- **River Recovery:** environmental trade-offs and wastewater capacity.
- **Finance Squeeze:** lifecycle deferral and financial resilience.
- **Cascade at Medway:** dependency risk and operational response.
- **Climate Whiplash:** adaptive capacity across changing hazards.

## Debrief questions

1. Which planned spend prevented risk and which spend only responded after failure?
2. Where did a functional dependency increase customers affected or environmental exposure?
3. What uncertainty was reduced, and did that information change the programme?
4. Which outcome improved at the expense of another stakeholder?
5. Did the team protect non-adjustable statutory proxies or treat them like preferences?
6. Which model assumption most influenced the decision, and how would it be validated?
7. What should be changed in the code, data or scoring before the next use?

## Using the leaderboard well

The leaderboard is a discussion aid, not a performance appraisal. Publish aliases rather than full names. Do not require participation. Compare score breakdowns and decision evidence, not only rank. If teams exploit a scoring weakness, treat that as useful model-governance evidence and amend the rule transparently.

## Evidence to capture

- Challenge, random seed and model version.
- Strategy export and score breakdown.
- A screenshot of the annual round that changed the team's plan.
- One assumption challenged by another discipline.
- One model improvement entered into a backlog.

## Safety and inclusion

- Never use the simulator to judge an individual's professional competence.
- Do not enter live customer, asset, security, commercial or personal data.
- Keep the synthetic model boundary visible.
- Provide a non-public option for participants who do not want an alias on the board.
````

## `docs/LEADERBOARD_DEPLOYMENT.md`

````markdown
# Public leaderboard deployment and operations

## What is stored

Each public entry contains:

- player-chosen public alias;
- optional organisation;
- challenge identifier and name;
- verified score and four-part breakdown;
- server-issued run identifier;
- completion timestamp.

The application does not request or store an email address. Scenario inputs and asset-level decisions are not written to the leaderboard.

## Production configuration

Create an Upstash Redis database or compatible Vercel Marketplace integration. Add these server-side environment variables to Preview and Production:

```text
KV_REST_API_URL=https://...
KV_REST_API_TOKEN=...
LEADERBOARD_SIGNING_SECRET=<32+ random characters>
```

`UPSTASH_REDIS_REST_URL` and `UPSTASH_REDIS_REST_TOKEN` are supported alternatives. Generate the signing secret with a password manager or `python -c "import secrets; print(secrets.token_urlsafe(48))"`.

Redeploy after adding variables. `/api/config` and `/api/leaderboard` should report `production_ready: true` and `mode: public-persistent`.

Without these variables the app uses process-memory demo storage. It is intentionally labelled **demo storage** and will reset when the process restarts.

## Integrity controls

1. The simulation server calculates the score.
2. It signs a receipt containing challenge, score, breakdown, random run ID and 24-hour expiry.
3. Publication verifies the HMAC signature and expiry.
4. Redis `SET ... NX` claims the run ID so a completed run can be published once.
5. Guided challenges enforce budget, tariff and programme-size limits before simulation.

These controls discourage casual manipulation; they are not an anti-cheat system for high-stakes competition.

## Operational checks

- Confirm HTTPS and server-only environment variables.
- Test one score in Preview before Production.
- Confirm no browser response or client source contains the Redis token or signing secret.
- Review aliases periodically for inappropriate or identifying content.
- Define an owner and a deletion route before inviting external participants.
- Set a retention period appropriate to the event or training programme.
- Rotate the signing secret if exposed; existing unpublished receipts will become invalid.

## Removal

Entries are Redis sorted-set members under `sww:v08:leaderboard:<challenge-id>`. An authorised operator can inspect and remove the JSON member using the Redis provider console. The demonstrator intentionally does not expose a public deletion or administration endpoint.

## Privacy notice wording

> Publishing is optional. Your chosen alias, optional organisation, challenge score and completion time will be publicly visible. Do not use an email address or other sensitive information. Contact the board owner if you need an entry removed.

Adapt and approve this wording through the organisation's normal privacy process before a public launch.
````

## `public/app.js`

````javascript
const $ = (s) => document.querySelector(s);
const $$ = (s) => [...document.querySelectorAll(s)];
const money = (v, d = 1) => `£${Number(v || 0).toFixed(d)}m`;
const clamp = (n, a, b) => Math.max(a, Math.min(b, n));
const esc = (value) => String(value ?? "").replace(/[&<>"']/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[char]));
const shortDate = (value) => new Intl.DateTimeFormat("en-GB", { day: "2-digit", month: "short", year: "numeric" }).format(new Date(value));

const state = {
  config: null,
  assets: [],
  filtered: [],
  selectedAsset: null,
  request: null,
  result: null,
  timelineIndex: 0,
  saved: JSON.parse(localStorage.getItem("sww-scenarios-v08") || "[]"),
  leaderboard: [],
  leaderboardChallenge: "drought-2030",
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
  if (view === "leaderboard") loadLeaderboard();
}

function selectMode(mode, challenge = null) {
  state.request = defaultRequest();
  state.request.mode = mode;
  if (mode === "guided" && challenge) {
    state.request.challenge_id = challenge.id;
    state.request.name = challenge.name;
    state.request.horizon_years = challenge.horizon_years;
    Object.assign(state.request.policies, challenge.policy_defaults || {});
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
      <span class="tag guided">${challenge.difficulty || "Guided"} · ${challenge.horizon_years} rounds</span>
      <h3>${challenge.name}</h3><p>${challenge.brief}</p>
       <ul>${challenge.objectives.map((item) => `<li>${item.label}</li>`).join("")}</ul>
       <small class="challenge-rules">Budget and tariff caps keep public scores comparable.</small>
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
  renderNetworkSummary();
}

function renderNetworkSummary() {
  const zones = state.config.zones || [];
  $("#networkSummary").innerHTML = zones.map((zone) => {
    const count = state.assets.filter((asset) => asset.zone_id === zone.id).length;
    const dependencies = state.assets.filter((asset) => asset.zone_id === zone.id && asset.dependency_ids?.length).length;
    return `<div><span>${esc(zone.name)}</span><b>${count} assets</b><small>${dependencies} connected dependencies</small></div>`;
  }).join("");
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
    <div class="network-path"><span>${esc(asset.zone_name)}</span><b>Network tier ${asset.network_tier}</b><small>${asset.dependency_ids?.length ? `Depends on ${asset.dependency_ids.join(", ")}` : "Upstream source asset"}</small></div>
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
  if (challenge) $("#objectivePanel").innerHTML = `<b>${challenge.name} objectives</b>${challenge.objectives.map((item) => `<span>◉ ${item.label}</span>`).join("")}<small>Fair-play limits: CAPEX ≤ £${challenge.rules.capex_max_m}m/y · maintenance ≤ £${challenge.rules.maintenance_max_m}m/y · tariff ≤ ${challenge.rules.tariff_max_pct}%/y · ${challenge.rules.intervention_max} planned actions.</small>`;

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
    ...(state.result.competitive.eligible ? [["Leaderboard", state.result.competitive.score, "competitive"]] : []),
    ["Value", summary.final_value_score, "score"], ["Service", summary.final_service_score, "score"],
    ["Customer", summary.final_customer_score, "score"], ["Environment", summary.final_environment_score, "score"],
    ["Compliance", summary.final_compliance_score, "score"], ["Total CAPEX", money(summary.total_capex_m), "money"],
  ];
  $("#scoreCards").innerHTML = cards.map(([label, value, type]) => `<div class="score-card ${type}"><span>${label}</span><strong>${value}</strong><small>${type === "competitive" ? "out of 1,000" : type === "score" ? "out of 100" : "over horizon"}</small></div>`).join("");
  $("#publishScore").classList.toggle("hidden", !state.result.competitive.eligible);
  $("#timelineSlider").max = state.result.timeline.length - 1;
  $("#timelineSlider").value = state.timelineIndex;
  renderTimelineYear(); renderTrajectory(); renderDebrief(); renderLearningReview();
}

function renderTimelineYear() {
  const year = state.result.timeline[state.timelineIndex];
  $("#timelineYear").textContent = year.year;
  $("#timelineSlider").value = state.timelineIndex;
  const eventHtml = year.events.length ? year.events.map((event) => `<span class="event-chip">${event.replaceAll("_", " ")}</span>`).join("") : `<span class="quiet">No scripted shock</span>`;
  $("#yearDetail").innerHTML = `<div class="year-summary"><div><p class="eyebrow">Round ${year.step}</p><h2>${year.failures.length} failures · ${year.completed_interventions.length} completed · ${year.deferred_interventions.length} deferred</h2><div>${eventHtml}</div></div><div class="year-score"><span>Value</span><strong>${year.value_score}</strong></div></div>
    <div class="environment-strip"><div><span>${year.environment_state.headline}</span><b>${year.environment_state.rainfall_index}</b><small>rainfall index</small></div><div><span>Temperature anomaly</span><b>+${year.environment_state.temperature_anomaly_c}°C</b><small>synthetic climate state</small></div><div><span>Catchment level</span><b>${year.environment_state.catchment_level_pct}%</b><small>synthetic storage context</small></div><div><span>Connected impact</span><b>${year.metrics.customers_affected.toLocaleString("en-GB")}</b><small>customers affected</small></div></div>
    <div class="year-kpis"><div><span>CAPEX</span><b>${money(year.capex_m)}</b></div><div><span>OPEX</span><b>${money(year.opex_m)}</b></div><div><span>Interruptions</span><b>${year.metrics.interruptions_minutes} min</b></div><div><span>Water available</span><b>${year.metrics.water_availability_pct}%</b></div><div><span>Cascades</span><b>${year.metrics.cascade_failures}</b></div><div><span>Gearing</span><b>${year.metrics.gearing_pct}%</b></div></div>
    <div class="zone-impact-grid">${year.zone_impacts.map((zone) => `<div class="zone-impact"><b>${esc(zone.zone_name)}</b><span>Water ${zone.water_availability_pct}% · wastewater ${zone.wastewater_capacity_pct}%</span><small>${zone.failed_assets} failures · ${zone.customers_at_risk.toLocaleString("en-GB")} customers at risk</small></div>`).join("")}</div>
    <div class="round-columns"><div><h3>Operations log</h3>${[...year.completed_interventions.map((item) => `✓ ${item.action} · ${item.asset_name}`), ...year.deferred_interventions.map((item) => `↷ deferred ${item.action} · ${item.asset_name || item.asset_id}`)].map((line) => `<p>${line}</p>`).join("") || "<p>No planned intervention activity.</p>"}</div><div><h3>Failures and response</h3>${year.failures.slice(0, 8).map((item) => `<p><b>${item.cascade ? "↳ cascade · " : ""}${item.asset_name}</b><small>${item.zone_name} · ${item.response.replaceAll("_", " ")} · ${item.customers_affected.toLocaleString("en-GB")} customers</small></p>`).join("") || "<p>No stochastic failures this round.</p>"}</div></div>`;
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
  if (result.competitive.eligible) html += `<div class="verified-score"><span>Verified challenge score</span><strong>${result.competitive.score} / 1,000</strong><small>Objectives ${result.competitive.breakdown.objectives} · value ${result.competitive.breakdown.value} · resilience ${result.competitive.breakdown.resilience} · stewardship ${result.competitive.breakdown.stewardship}</small></div>`;
  html += `<h3>Decision prompts</h3><ul><li>Which spend prevented risk, and which only responded after failure?</li><li>Where did an upstream dependency amplify customer or environmental impact?</li><li>Did inspections materially change the intervention programme?</li><li>Which customer or environmental consequence was displaced by a financial choice?</li><li>Were statutory proxies protected, or treated like adjustable policy?</li></ul><p class="privacy-note">Player identity is not collected during simulation. Publishing a score is optional and uses a public alias only.</p>`;
  $("#debrief").innerHTML = html;
}

function renderLearningReview() {
  $("#learningReview").innerHTML = state.result.learning_review.map((item) => `<article><div class="learning-score" style="--score:${item.score}%"><strong>${item.score}</strong><span>${esc(item.label)}</span></div><p>${esc(item.evidence)}</p><small><b>Reflect:</b> ${esc(item.next_step)}</small></article>`).join("");
}

function saveScenario() {
  const entry = { request: structuredClone(state.request), summary: state.result.summary, savedAt: new Date().toISOString() };
  state.saved = [...state.saved.filter((item) => item.request.name !== entry.request.name), entry].slice(-4);
  localStorage.setItem("sww-scenarios-v08", JSON.stringify(state.saved));
  toast("Scenario saved locally for comparison");
}

function renderSaved() {
  if (!state.saved.length) {
    $("#savedScenarios").innerHTML = `<article class="mode-card"><h3>No saved scenarios</h3><p>Run and save alternatives. Data stays in this browser.</p></article>`;
    $("#comparisonResult").innerHTML = `<div class="empty-state"><b>Save at least two scenarios</b><p>Run a scenario, save it, adjust the plan and run again.</p></div>`;
    return;
  }
  $("#savedScenarios").innerHTML = state.saved.map((item, index) => `<article class="saved-card"><label><input type="checkbox" class="compare-check" data-i="${index}" ${state.saved.length <= 4 ? "checked" : ""}><span></span></label><div><p class="eyebrow">${item.request.mode}</p><h3>${item.request.name}</h3><p>Value ${item.summary.final_value_score} · failures ${item.summary.total_failures} · CAPEX ${money(item.summary.total_capex_m)}</p></div><button class="remove-saved" data-i="${index}">×</button></article>`).join("") + `<button class="primary compare-button" id="runComparison">Compare selected futures</button>`;
  $$(".remove-saved").forEach((button) => button.onclick = () => { state.saved.splice(+button.dataset.i, 1); localStorage.setItem("sww-scenarios-v08", JSON.stringify(state.saved)); renderSaved(); });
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

async function loadLeaderboard() {
  if (!state.config) return;
  const challengeId = $("#leaderboardChallenge").value || state.leaderboardChallenge;
  state.leaderboardChallenge = challengeId;
  try {
    const board = await api(`/api/leaderboard?challenge_id=${encodeURIComponent(challengeId)}&limit=50`);
    state.leaderboard = board.items;
    $("#leaderboardTitle").textContent = `${board.challenge_name} ranking`;
    $("#leaderboardScoring").textContent = board.scoring;
    $("#leaderboardMode").textContent = board.status.production_ready ? "public board live" : "demo storage";
    $("#leaderboardMode").className = `tag ${board.status.production_ready ? "calculated" : "warn"}`;
    $("#leaderboardRows").innerHTML = board.items.map((item) => `<tr class="${item.rank <= 3 ? `podium podium-${item.rank}` : ""}"><td><b>${item.rank <= 3 ? ["🥇", "🥈", "🥉"][item.rank - 1] : `#${item.rank}`}</b></td><td><b>${esc(item.display_name)}</b></td><td>${esc(item.organisation || "—")}</td><td><strong>${item.score}</strong></td><td>${item.breakdown.objectives}</td><td>${item.breakdown.value}</td><td>${item.breakdown.resilience}</td><td>${shortDate(item.completed_at)}</td></tr>`).join("");
    $("#leaderboardEmpty").classList.toggle("hidden", board.items.length > 0);
    if (challengeId === "drought-2030") {
      $("#homeLeaders").innerHTML = board.items.slice(0, 3).map((item) => `<div><b>#${item.rank} ${esc(item.display_name)}</b><strong>${item.score}</strong></div>`).join("") || `<span>No published scores yet — set the benchmark.</span>`;
    }
  } catch (error) {
    $("#leaderboardRows").innerHTML = "";
    $("#leaderboardEmpty").classList.remove("hidden");
    $("#leaderboardEmpty").innerHTML = `<b>Leaderboard unavailable</b><p>${esc(error.message)}</p>`;
  }
}

function openPublish() {
  if (!state.result?.competitive?.eligible) return toast("Complete a guided challenge before publishing", true);
  const challengeId = state.result.scenario.challenge_id;
  state.leaderboardChallenge = challengeId;
  $("#leaderboardChallenge").value = challengeId;
  $("#publishHeading").textContent = `${state.result.scenario.name} · ${state.result.competitive.score} points`;
  $("#publishPanel").classList.remove("hidden");
  show("leaderboard");
  $("#publishPanel").scrollIntoView({ behavior: "smooth", block: "start" });
}

async function submitScore() {
  if (!state.result?.competitive?.receipt) return toast("No verified score receipt is available", true);
  const button = $("#submitScore");
  button.disabled = true; button.textContent = "Publishing…";
  try {
    const response = await api("/api/leaderboard/submit", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        display_name: $("#playerAlias").value,
        organisation: $("#playerOrganisation").value,
        public_consent: $("#publicConsent").checked,
        receipt: state.result.competitive.receipt,
      }),
    });
    toast(`Published at rank #${response.entry.rank}`);
    $("#publishPanel").classList.add("hidden");
    await loadLeaderboard();
  } catch (error) { toast(`Could not publish: ${error.message}`, true); }
  finally { button.disabled = false; button.textContent = "Publish verified score"; }
}

async function boot() {
  try {
    [state.config, state.assets] = await Promise.all([api("/api/config"), api("/api/assets").then((data) => data.items)]);
    state.request = defaultRequest();
    $("#leaderboardChallenge").innerHTML = state.config.challenges.map((item) => `<option value="${item.id}">${esc(item.name)} · ${esc(item.difficulty || "Guided")}</option>`).join("");
    $("#leaderboardChallenge").value = state.leaderboardChallenge;
    renderChallenges(); renderAssets(); renderPlan(); renderSaved(); loadLeaderboard();
    $("#limitations").innerHTML = state.config.model_limitations.map((item) => `<li>${item}</li>`).join("");
  } catch (error) {
    document.querySelector("main").innerHTML = `<article class="empty-page"><h1>Application could not start</h1><p>${error.message}</p></article>`;
  }
}

$$('[data-view]').forEach((button) => button.onclick = () => show(button.dataset.view));
$("#guidedStart").onclick = $("#guidedCard").onclick = () => { const panel = $("#challengePanel"); panel.classList.remove("hidden"); panel.scrollIntoView({ behavior: "smooth", block: "start" }); };
$("#closeChallenges").onclick = () => $("#challengePanel").classList.add("hidden");
$("#sandboxStart").onclick = $("#sandboxCard").onclick = () => selectMode("sandbox");
$("#systemFilter").onchange = renderAssets; $("#assetSearch").oninput = renderAssets;
$("#addEvent").onclick = () => { state.request.events.push({ event_type: "drought", year: 2, severity: 1 }); renderEvents(); };
$("#runSimulation").onclick = runSimulation;
$("#timelineSlider").oninput = () => { state.timelineIndex = +$("#timelineSlider").value; renderTimelineYear(); };
$("#prevYear").onclick = () => { state.timelineIndex = clamp(state.timelineIndex - 1, 0, state.result.timeline.length - 1); renderTimelineYear(); };
$("#nextYear").onclick = () => { state.timelineIndex = clamp(state.timelineIndex + 1, 0, state.result.timeline.length - 1); renderTimelineYear(); };
$("#saveScenario").onclick = saveScenario; $("#exportCsv").onclick = exportCsv;
$("#publishScore").onclick = openPublish;
$("#closePublish").onclick = () => $("#publishPanel").classList.add("hidden");
$("#submitScore").onclick = submitScore;
$("#leaderboardChallenge").onchange = loadLeaderboard;
$("#refreshLeaderboard").onclick = loadLeaderboard;
$("#clearSaved").onclick = () => { state.saved = []; localStorage.removeItem("sww-scenarios-v08"); renderSaved(); };

boot();
````

## `public/index.html`

````html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="description" content="South Weald Water synthetic asset-management learning simulator">
  <title>South Weald Water · Simulator v0.8</title>
  <link rel="stylesheet" href="/styles.css">
</head>
<body>
  <header class="topbar">
    <button class="brand" data-view="home" aria-label="South Weald Water home">
      <span class="brand-mark">S</span><span><b>South Weald Water</b><small>Connected learning simulator · v0.8</small></span>
    </button>
    <nav id="nav">
      <button data-view="home" class="active">Start</button>
      <button data-view="portfolio">World</button>
      <button data-view="plan">Plan</button>
      <button data-view="results">Timeline</button>
      <button data-view="compare">Compare</button>
      <button data-view="leaderboard">Leaderboard</button>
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

      <article class="leaderboard-teaser">
        <div><p class="eyebrow">Public challenge board</p><h2>How does your strategy compare?</h2><p>Complete the same constrained challenge, then publish a server-verified score using a public alias. No email address is collected.</p></div>
        <div id="homeLeaders" class="mini-leaders"><span>Loading current leaders…</span></div>
        <button class="secondary inverse" data-view="leaderboard">View leaderboard</button>
      </article>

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
      <div id="networkSummary" class="network-summary"></div>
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
        <div class="page-head"><div><p class="eyebrow">Operations log and debrief</p><h1 id="resultTitle">Scenario result</h1><p>Move through annual rounds to inspect decisions, shocks, dependencies, geographic impacts and measurable consequences.</p></div><div class="result-actions"><button class="primary hidden" id="publishScore">Publish score</button><button class="secondary" id="saveScenario">Save for comparison</button><button class="secondary" id="exportCsv">Export timeline CSV</button></div></div>
        <div id="scoreCards" class="score-cards"></div>
        <article class="timeline-card"><div class="timeline-top"><button id="prevYear" class="round">←</button><div><span>Annual round</span><strong id="timelineYear">—</strong></div><input id="timelineSlider" type="range" min="0" max="0" value="0"><button id="nextYear" class="round">→</button></div><div id="yearDetail" class="year-detail"></div></article>
        <div class="results-grid"><article class="panel"><div class="panel-title"><h2>Value trajectory</h2><span class="tag calculated">calculated</span></div><div id="trajectory"></div></article><article class="panel"><div class="panel-title"><h2>Requirements status</h2><span class="tag locked">statutory separated</span></div><div id="requirementResults"></div></article></div>
        <div class="results-grid"><article class="panel"><h2>Highest residual asset risks</h2><div id="finalAssets"></div></article><article class="panel"><h2>Guided objectives and debrief</h2><div id="debrief"></div></article></div>
        <article class="panel"><div class="panel-title"><div><p class="eyebrow">Evidence-led development</p><h2>Asset management learning review</h2></div><span class="tag calculated">not certification</span></div><div id="learningReview" class="learning-review"></div></article>
      </div>
    </section>

    <section id="compare" class="view">
      <div class="page-head"><div><p class="eyebrow">Alternative futures</p><h1>Scenario comparison</h1><p>Compare trade-offs across up to four locally saved strategies. No player identity is collected or sent.</p></div><button class="secondary" id="clearSaved">Clear saved scenarios</button></div>
      <div id="savedScenarios" class="saved-grid"></div>
      <div id="comparisonResult" class="panel"><div class="empty-state"><b>Save at least two scenarios</b><p>Run a scenario, save it, adjust the plan and run again.</p></div></div>
    </section>

    <section id="leaderboard" class="view">
      <div class="leaderboard-hero">
        <div><p class="eyebrow">Public, comparable, privacy-conscious</p><h1>Challenge leaderboard</h1><p>Every published score comes from a completed guided run and a server-signed receipt. Rankings reward objectives, balanced value, resilience and stewardship—not spending alone.</p></div>
        <div class="leaderboard-score"><span>Maximum</span><strong>1,000</strong><small>verified points</small></div>
      </div>
      <div class="leaderboard-toolbar"><label>Challenge<select id="leaderboardChallenge"></select></label><button class="secondary" id="refreshLeaderboard">Refresh</button><span id="leaderboardMode" class="tag"></span></div>
      <article id="publishPanel" class="panel publish-panel hidden">
        <div class="panel-title"><div><p class="eyebrow">Publish this run</p><h2 id="publishHeading">Add your score</h2></div><button class="text-button" id="closePublish">Close</button></div>
        <p>Choose an alias you are comfortable displaying publicly. Do not enter your email address. Organisation is optional.</p>
        <div class="publish-grid"><label>Public alias<input id="playerAlias" maxlength="30" placeholder="e.g. Network Navigator"></label><label>Organisation (optional)<input id="playerOrganisation" maxlength="50" placeholder="e.g. AtkinsRéalis"></label></div>
        <label class="consent"><input id="publicConsent" type="checkbox"><span>I agree that this alias, optional organisation, score and completion time can appear on the public leaderboard.</span></label>
        <button class="primary" id="submitScore">Publish verified score</button>
      </article>
      <article class="table-card leaderboard-table"><div class="table-head"><b id="leaderboardTitle">Current ranking</b><span id="leaderboardScoring"></span></div><div class="asset-table-wrap"><table><thead><tr><th>Rank</th><th>Player</th><th>Organisation</th><th>Score</th><th>Objectives</th><th>Value</th><th>Resilience</th><th>Completed</th></tr></thead><tbody id="leaderboardRows"></tbody></table></div><div id="leaderboardEmpty" class="empty-state hidden"><b>No published scores yet</b><p>Complete this guided challenge and be the first on the board.</p></div></article>
      <div class="scoring-grid"><article class="panel"><h2>How scoring works</h2><ul><li><b>40% objectives:</b> achieve the stated board-level outcomes.</li><li><b>30% value:</b> protect balanced service, customer, environment, finance and compliance value.</li><li><b>15% resilience:</b> reduce failures, cascading effects, customer impact and deferred work.</li><li><b>15% stewardship:</b> protect environmental and statutory-proxy outcomes.</li></ul></article><article class="panel"><h2>Fair-play boundary</h2><p>Guided challenges cap budgets, tariff movement and programme size. Scores are signed by the server after simulation and a completed run can only be published once.</p><p class="privacy-note">Public records contain alias, optional organisation, challenge, score and completion time. No email address is requested or stored.</p></article></div>
    </section>

    <section id="learn" class="view">
      <div class="page-head"><div><p class="eyebrow">IAM and ISO line of sight</p><h1>Why the game behaves this way</h1><p>Learning explanations connect organisational value to decisions, lifecycle delivery, information, risk and outcomes.</p></div></div>
      <div class="learning-grid"><article class="panel"><h2>Line of sight</h2><ol class="line-sight"><li><b>Stakeholder value</b><span>Service, customers, environment, finance and compliance.</span></li><li><b>Objectives and guardrails</b><span>Adjustable policies operate inside non-adjustable statutory proxies.</span></li><li><b>Information and uncertainty</b><span>Estimated condition improves through inspection.</span></li><li><b>Lifecycle decisions</b><span>Maintain, refurbish, replace or accept/defer risk.</span></li><li><b>Measured consequences</b><span>Failures, expenditure, bills, pollution, debt and value.</span></li></ol></article><article class="panel"><h2>Decision lessons</h2><div class="lesson"><b>Inspection is not repair</b><p>It reduces uncertainty and can change priorities, but does not remove underlying deterioration.</p></div><div class="lesson"><b>Lowest cost is not highest value</b><p>Deferred work can protect near-term cash while increasing failure, customer and environmental exposure.</p></div><div class="lesson"><b>Requirements are not all adjustable</b><p>Operating policies can be explored; statutory duties cannot be switched off by the player.</p></div><div class="lesson"><b>Optimisation needs judgement</b><p>The model makes trade-offs visible but does not produce a real-world optimal plan.</p></div></article></div>
      <article class="panel case-study"><p class="eyebrow">Coded resource case study</p><h2>From static guidance to an inspectable decision laboratory</h2><div class="case-grid"><div><b>1 · Make the system visible</b><p>Code connects assets, dependencies, budgets, uncertainty, shocks and stakeholder outcomes in one reproducible model.</p></div><div><b>2 · Make judgement discussable</b><p>Teams can replay the same seed, compare strategies and use evidence—not hindsight—to explain trade-offs.</p></div><div><b>3 · Make learning measurable</b><p>Challenge objectives, a five-dimension learning review and the leaderboard turn a workshop into observable practice.</p></div><div><b>4 · Keep boundaries explicit</b><p>Source labels, synthetic data, locked statutory proxies and model limitations prevent the demonstrator being mistaken for a live digital twin.</p></div></div><p>Use the facilitator guide and case-study documentation supplied with the source to run team exercises, retrospectives and coded-resource demonstrations.</p></article>
      <article class="panel limitations"><h2>Model boundaries</h2><ul id="limitations"></ul></article>
    </section>
  </main>

  <div id="toast" role="status" aria-live="polite"></div>
  <script src="/app.js"></script>
</body>
</html>
````

## `public/styles.css`

````css
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
:root{--ink:#15322e;--muted:#667d78;--paper:#fff;--bg:#f3f7f5;--line:#d8e5e1;--teal:#087f6c;--mint:#20b99a;--navy:#123e55;--amber:#d39a27;--red:#c8534f;--blue:#3d74b8;--shadow:0 14px 45px #173f3813;font-family:'DM Sans',sans-serif;color:var(--ink);background:var(--bg);font-synthesis:none}*{box-sizing:border-box}body{margin:0}button,input,select{font:inherit}button{cursor:pointer}.topbar{height:72px;display:flex;align-items:center;padding:0 4vw;gap:30px;background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:30}.brand{display:flex;align-items:center;gap:11px;border:0;background:none;text-align:left;color:var(--ink);min-width:260px}.brand-mark{width:39px;height:39px;border-radius:15px;background:linear-gradient(145deg,#22c1a2,#087f6c);display:grid;place-items:center;color:white;font:800 18px Manrope;box-shadow:0 8px 20px #0d8b7540}.brand b,.brand small{display:block}.brand b{font-family:Manrope}.brand small{font-size:10px;color:var(--muted);margin-top:2px}.topbar nav{align-self:stretch;display:flex}.topbar nav button{border:0;background:none;padding:0 15px;color:var(--muted);font-weight:700;border-bottom:3px solid transparent}.topbar nav button:hover,.topbar nav button.active{color:var(--teal);border-bottom-color:var(--mint)}.model-badge{margin-left:auto;font-size:11px;color:var(--muted);display:flex;gap:7px;align-items:center}.model-badge i{width:8px;height:8px;border-radius:50%;background:var(--amber);box-shadow:0 0 0 5px #d39a2720}main{max-width:1500px;margin:auto;padding:34px 4vw 70px}.view{display:none}.view.active{display:block}.hero{background:linear-gradient(135deg,#103d52,#086e67);color:#fff;border-radius:25px;padding:50px;display:flex;justify-content:space-between;align-items:center;gap:40px;position:relative;overflow:hidden;box-shadow:0 24px 60px #143d5828}.hero:after{content:'';position:absolute;width:420px;height:420px;border:90px solid #fff000d;border-radius:50%;right:-180px;top:-220px}.hero>div:first-child{max-width:830px;z-index:1}.eyebrow{margin:0;color:#2bc5aa;text-transform:uppercase;letter-spacing:1.6px;font-size:10px;font-weight:800}.hero h1,.page-head h1{font:800 clamp(32px,4.6vw,58px)/1.06 Manrope;margin:9px 0 17px;letter-spacing:-2px}.hero p{max-width:780px;color:#d4ece8;line-height:1.6}.hero-actions{display:flex;gap:10px;margin:24px 0 10px}.primary,.secondary,.text-button{border-radius:9px;padding:10px 15px;font-weight:800}.primary{background:var(--teal);border:1px solid var(--teal);color:white}.primary:hover{background:#086b5d}.secondary{background:#fff;border:1px solid var(--teal);color:var(--teal)}.secondary.inverse{background:#ffffff12;color:#fff;border-color:#ffffff66}.text-button{border:0;background:none;color:var(--teal)}button:disabled{opacity:.55;cursor:wait}.disclaimer{font-size:11px!important;color:#aed0ca!important}.hero-score{min-width:230px;padding:24px;background:#ffffff12;border:1px solid #ffffff25;border-radius:18px;z-index:1}.hero-score>span,.hero-score>strong,.hero-score>small{display:block}.hero-score strong{font:800 55px Manrope;margin:2px 0}.mini-grid{display:grid;grid-template-columns:1fr 1fr;gap:7px;margin-top:18px}.mini-grid span{padding:7px;background:#ffffff13;border-radius:7px;font-size:10px}.section-head,.page-head,.panel-title{display:flex;justify-content:space-between;align-items:flex-start;gap:25px}.section-head{margin:32px 0 15px}.section-head h2,.panel h2,.table-card h2{font:700 22px Manrope;margin:6px 0}.page-head{align-items:flex-end;margin-bottom:20px}.page-head h1{font-size:40px;margin-bottom:8px}.page-head p{color:var(--muted);max-width:850px}.mode-grid,.challenge-grid,.learning-grid,.results-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}.mode-card,.challenge-card,.panel,.table-card,.map-card,.asset-detail,.timeline-card,.saved-card{background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow)}.mode-card{padding:27px;position:relative;overflow:hidden}.mode-card:after{content:'';position:absolute;width:120px;height:120px;border-radius:50%;right:-45px;top:-45px;background:#20b99a12}.mode-card h3,.challenge-card h3,.saved-card h3{font:700 23px Manrope;margin:10px 0}.mode-card p,.challenge-card p{color:var(--muted);line-height:1.55}.mode-icon{display:grid;place-items:center;width:42px;height:42px;border-radius:13px;background:#e4f7f1;color:var(--teal);font-size:24px}.panel{padding:24px}.panel.hidden,.hidden{display:none!important}.challenge-grid{grid-template-columns:repeat(3,1fr)}.challenge-card{padding:23px}.challenge-card ul{padding-left:18px;color:var(--muted);min-height:85px;font-size:12px}.provenance-strip{display:flex;gap:25px;flex-wrap:wrap;margin-top:20px;padding:16px 20px;background:#fff;border:1px solid var(--line);border-radius:13px;font-size:11px;color:var(--muted)}.dot,.asset-dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px}.simulated{background:#fff0ce!important;color:#8d630e!important}.calculated{background:#ddf6ee!important;color:#087f6c!important}.real{background:#e7f0ff!important;color:#3469aa!important}.dot.simulated{background:var(--amber)!important}.dot.calculated{background:var(--mint)!important}.dot.real{background:var(--blue)!important}.filters,.run-box,.result-actions{display:flex;gap:9px;align-items:center}.filters input,.filters select,.run-box input{border:1px solid var(--line);padding:10px;border-radius:8px;background:#fff}.run-box label{font-size:10px;color:var(--muted)}.run-box input{display:block;margin-top:4px}.world-grid{display:grid;grid-template-columns:minmax(600px,1fr) 350px;gap:18px;min-height:600px}.map-card{padding:18px}.asset-map{height:530px;position:relative;border-radius:13px;overflow:hidden;background:linear-gradient(150deg,#d8ece7,#edf5ed);border:1px solid #cfe1dd}.asset-map:before{content:'';position:absolute;inset:8% 6%;border-radius:50% 20% 55% 30%;background:#dce7cc;transform:rotate(-7deg);box-shadow:inset 0 0 50px #759a6d15}.coast{position:absolute;right:-4%;top:4%;width:32%;height:96%;background:#cfe7ef;border-radius:60% 0 0 55%}.map-key{display:flex;gap:15px;margin-bottom:12px;font-size:10px;color:var(--muted)}.asset-dot.good,.map-asset.good{background:var(--mint)}.asset-dot.watch,.map-asset.watch{background:var(--amber)}.asset-dot.poor,.map-asset.poor{background:var(--red)}.map-asset{position:absolute;width:13px;height:13px;border:2px solid #fff;border-radius:50%;transform:translate(-50%,-50%);box-shadow:0 2px 6px #0005;z-index:3}.map-asset:hover{transform:translate(-50%,-50%) scale(1.7);z-index:5}.map-label{position:absolute;color:#456b6244;font:800 19px Manrope;letter-spacing:4px}.map-label.north{top:15px;right:15px;font-size:12px}.map-label.kent{top:33%;left:35%}.map-label.sussex{bottom:23%;left:22%;font-size:14px}.asset-detail{padding:25px}.asset-detail label{display:block;font-size:11px;color:var(--muted);margin-top:13px}.asset-detail select,.asset-detail input{width:100%;padding:9px;border:1px solid var(--line);border-radius:7px;margin-top:5px}.metric-grid,.year-kpis{display:grid;grid-template-columns:1fr 1fr;gap:9px}.metric-grid div,.year-kpis div{background:#f4f8f7;padding:11px;border-radius:9px}.metric-grid span,.metric-grid b,.year-kpis span,.year-kpis b{display:block}.metric-grid span,.year-kpis span{font-size:9px;color:var(--muted);text-transform:uppercase}.uncertainty-note{background:#fff7e8;border-left:3px solid var(--amber);padding:11px;margin-top:14px;font-size:11px}.uncertainty-note p{margin:3px 0;color:var(--muted)}.mini-form{display:grid;grid-template-columns:1fr 1fr;gap:8px}.table-card{margin-top:18px;overflow:hidden}.table-head{padding:17px 21px;display:flex;justify-content:space-between;color:var(--muted);font-size:11px}.table-head b{color:var(--ink)}.asset-table-wrap{max-height:520px;overflow:auto}table{width:100%;border-collapse:collapse}th,td{padding:11px 15px;border-top:1px solid #edf2f0;text-align:left;font-size:12px}th{position:sticky;top:0;background:#f8fbfa;color:var(--muted);font-size:9px;text-transform:uppercase;z-index:2}td b,td small{display:block}td small{color:var(--muted);margin-top:2px}.condition{display:inline-grid;place-items:center;width:31px;height:25px;border-radius:6px;font-weight:800}.c1,.c2{background:#e0f7ef;color:#087f6c}.c3{background:#fff0ce;color:#8d630e}.c4,.c5{background:#fde6e4;color:#ad403b}.tag,.pill{display:inline-block;border-radius:999px;padding:4px 8px;font-size:9px;font-style:normal;font-weight:800;text-transform:uppercase;letter-spacing:.5px;background:#edf3f1;color:var(--muted)}.tag.water{background:#e7f0ff;color:#3469aa}.tag.wastewater{background:#f1e8ff;color:#7450a7}.tag.policy{background:#ddf6ee;color:var(--teal)}.tag.locked{background:#fde6e4;color:#ad403b}.tag.guided{background:#e7f0ff;color:#3469aa}.pill.warn{background:#fde6e4;color:var(--red)}.icon-button{border:0;background:#e4f7f1;color:var(--teal);border-radius:7px;padding:6px 9px}.empty-state,.empty-page{text-align:center;color:var(--muted);padding:70px 25px}.empty-state b,.empty-page h1{color:var(--ink)}.empty-page span{font-size:50px;color:#9fbcb5}.objective-panel{display:flex;gap:18px;align-items:center;flex-wrap:wrap;background:#e8f2ff;border:1px solid #c9dcf3;padding:13px 18px;border-radius:11px;margin-bottom:18px;font-size:11px}.strategy-layout{display:grid;grid-template-columns:minmax(550px,1fr) 390px;gap:18px}.strategy-layout>div{display:flex;flex-direction:column;gap:18px}.strategy-layout aside{display:flex;flex-direction:column;gap:18px}.sticky{position:sticky;top:90px}.helper{font-size:11px;color:var(--muted)}.weight-grid,.control-grid{display:grid;grid-template-columns:1fr 1fr;gap:11px}.weight-grid label,.control-grid label{font-size:10px;color:var(--muted)}.weight-grid label span,.control-grid label span{display:flex;align-items:center;border:1px solid var(--line);border-radius:8px;margin-top:5px;background:#fff}.weight-grid input,.control-grid input,.control-grid select{width:100%;border:0;padding:9px;background:transparent}.weight-grid i,.control-grid i{font-style:normal;padding:0 9px;color:#8ba09c;white-space:nowrap}.event-row{display:grid;grid-template-columns:1.5fr 1fr 1fr 32px;gap:8px;padding:9px 0;border-top:1px solid #edf2f0;align-items:end}.event-row select,.event-row input{width:100%;padding:8px;border:1px solid var(--line);border-radius:7px}.event-row label{font-size:9px;color:var(--muted)}.event-row label input{display:block;margin-top:3px}.event-row button,.plan-row button,.remove-saved{border:0;background:#fff0ef;color:var(--red);border-radius:7px;padding:8px}.empty-row{padding:15px;background:#f5f9f8;color:var(--muted);border-radius:8px;font-size:11px}.plan-row{display:grid;grid-template-columns:1fr 100px 32px;gap:7px;align-items:center;padding:10px 0;border-top:1px solid #edf2f0}.plan-row b,.plan-row small{display:block}.plan-row small{color:var(--muted)}.plan-row select{padding:7px;border:1px solid var(--line);border-radius:7px}.wide{width:100%;margin-top:13px}.statutory{border-color:#efcdca}.guardrail{padding:10px 0;border-top:1px solid #f2e3e1}.guardrail b,.guardrail small,.guardrail span{display:block}.guardrail small{color:var(--muted);margin:4px 0}.guardrail span{font-size:10px;color:var(--red)}.score-cards{display:grid;grid-template-columns:repeat(6,1fr);gap:11px;margin-bottom:17px}.score-card{background:#fff;border:1px solid var(--line);border-radius:13px;padding:16px}.score-card span,.score-card strong,.score-card small{display:block}.score-card span,.score-card small{font-size:9px;color:var(--muted);text-transform:uppercase}.score-card strong{font:800 25px Manrope;margin:5px 0}.timeline-card{padding:22px;margin-bottom:18px}.timeline-top{display:grid;grid-template-columns:40px 100px 1fr 40px;gap:13px;align-items:center}.timeline-top span,.timeline-top strong{display:block}.timeline-top span{font-size:9px;color:var(--muted);text-transform:uppercase}.timeline-top strong{font:800 23px Manrope}.timeline-top input{accent-color:var(--teal)}.round{width:38px;height:38px;border:1px solid var(--line);border-radius:50%;background:#fff;color:var(--teal)}.year-summary{display:flex;justify-content:space-between;align-items:center;margin:22px 0 13px;padding-top:18px;border-top:1px solid var(--line)}.year-summary h2{font:700 21px Manrope;margin:5px 0}.year-score{background:#e4f7f1;padding:12px 18px;border-radius:12px;text-align:center}.year-score span,.year-score strong{display:block}.year-score span{font-size:9px;color:var(--muted)}.year-score strong{font:800 30px Manrope;color:var(--teal)}.event-chip{display:inline-block;padding:4px 8px;background:#fff0ce;color:#8d630e;border-radius:999px;font-size:9px;margin-right:5px;text-transform:uppercase}.quiet{color:var(--muted);font-size:11px}.year-kpis{grid-template-columns:repeat(6,1fr)}.round-columns{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:18px}.round-columns>div{background:#f7faf9;padding:15px;border-radius:10px}.round-columns h3{margin-top:0}.round-columns p{font-size:11px}.round-columns small{display:block;color:var(--muted)}.trajectory{width:100%;height:230px}.trajectory line{stroke:#d7e5e1;stroke-width:1}.trajectory polyline{fill:none;stroke:var(--teal);stroke-width:3}.trajectory circle{fill:var(--mint)}.requirement-row,.residual-row{display:grid;grid-template-columns:1fr auto auto;gap:10px;padding:10px 0;border-top:1px solid #edf2f0;align-items:center;font-size:11px}.requirement-row b,.requirement-row small,.residual-row b,.residual-row small{display:block}.requirement-row small,.residual-row small{color:var(--muted)}.requirement-row strong{padding:4px 7px;border-radius:999px;font-size:9px}.requirement-row strong.met{background:#ddf6ee;color:var(--teal)}.requirement-row strong.at-risk{background:#fff0ce;color:#8d630e}.requirement-row strong.breached{background:#fde6e4;color:var(--red)}.requirement-row i{font-style:normal;color:var(--muted)}.objective-results p{padding:8px;border-radius:8px}.objective-results p.pass{background:#e9f8f3}.objective-results p.fail{background:#fff0ef}.objective-results small{display:block;margin-left:18px}.privacy-note{padding:10px;background:#f4f8f7;border-radius:8px;font-size:10px}.saved-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:18px}.saved-card{padding:17px;display:flex;gap:10px;position:relative}.saved-card label input{display:none}.saved-card label span{display:block;width:18px;height:18px;border:1px solid var(--line);border-radius:5px}.saved-card label input:checked+span{background:var(--teal);box-shadow:inset 0 0 0 4px #fff}.saved-card h3{font-size:17px;margin:4px 0}.saved-card p{font-size:10px;color:var(--muted)}.saved-card .remove-saved{position:absolute;right:8px;top:8px}.compare-button{grid-column:1/-1;justify-self:start}.comparison-table{overflow:auto}.learning-grid{align-items:start}.line-sight{list-style:none;padding:0;counter-reset:step}.line-sight li{display:grid;grid-template-columns:30px 1fr;padding:13px 0;border-top:1px solid #edf2f0;counter-increment:step}.line-sight li:before{content:counter(step);width:23px;height:23px;display:grid;place-items:center;border-radius:50%;background:#e4f7f1;color:var(--teal);font-weight:800}.line-sight b,.line-sight span{display:block}.line-sight span{color:var(--muted);font-size:11px;margin-top:3px}.lesson{padding:10px 0;border-top:1px solid #edf2f0}.lesson p{margin:4px 0}.limitations{margin-top:18px}.limitations li{margin:8px 0;color:var(--muted)}#toast{position:fixed;right:25px;bottom:25px;background:var(--ink);color:#fff;padding:12px 17px;border-radius:9px;opacity:0;transform:translateY(20px);pointer-events:none;transition:.2s;z-index:50}#toast.show{opacity:1;transform:none}#toast.error{background:var(--red)}

/* v0.8 connected-learning and public leaderboard components */
.leaderboard-teaser{margin-top:20px;padding:26px 28px;border-radius:18px;background:linear-gradient(120deg,#153f55,#0b6f68);color:#fff;display:grid;grid-template-columns:1.6fr 1fr auto;gap:22px;align-items:center;box-shadow:var(--shadow)}
.leaderboard-teaser h2{font:700 24px Manrope;margin:6px 0}.leaderboard-teaser p{color:#d7ebe8;margin:5px 0;line-height:1.5}.mini-leaders{display:grid;gap:5px}.mini-leaders div{display:flex;justify-content:space-between;padding:7px 10px;background:#ffffff12;border-radius:7px;font-size:11px}.mini-leaders strong{color:#7cf0d3}.mini-leaders span{color:#d7ebe8;font-size:11px}
.challenge-rules{display:block;color:var(--muted);margin:8px 0 14px}.network-summary{display:grid;grid-template-columns:repeat(5,1fr);gap:9px;margin-bottom:12px}.network-summary div{background:#fff;border:1px solid var(--line);border-radius:11px;padding:11px}.network-summary span,.network-summary b,.network-summary small{display:block}.network-summary span{color:var(--teal);font-size:9px;text-transform:uppercase;font-weight:800}.network-summary b{font:700 14px Manrope;margin:3px 0}.network-summary small{color:var(--muted);font-size:9px}.network-path{padding:10px 12px;background:#e8f2ff;border-radius:9px;margin:11px 0}.network-path span,.network-path b,.network-path small{display:block}.network-path span{font-size:9px;text-transform:uppercase;color:var(--blue)}.network-path small{color:var(--muted);margin-top:2px}
.objective-panel small{display:block;width:100%;color:#56718e;border-top:1px solid #c9dcf3;padding-top:8px}.score-card.competitive{background:linear-gradient(135deg,#153f55,#087f6c);border:0;color:#fff}.score-card.competitive span,.score-card.competitive small{color:#c7e7e1}.environment-strip{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:12px 0}.environment-strip div{background:#eaf3f0;border:1px solid #d6e6e1;padding:10px;border-radius:9px}.environment-strip span,.environment-strip b,.environment-strip small{display:block}.environment-strip span,.environment-strip small{font-size:9px;color:var(--muted)}.environment-strip b{font:700 18px Manrope;margin:3px 0}.zone-impact-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:7px;margin-top:12px}.zone-impact{padding:9px;background:#f8fbfa;border:1px solid #e4edeb;border-radius:8px}.zone-impact b,.zone-impact span,.zone-impact small{display:block}.zone-impact span{font-size:9px;margin:3px 0}.zone-impact small{font-size:8px;color:var(--muted)}.verified-score{background:linear-gradient(120deg,#153f55,#087f6c);color:#fff;border-radius:10px;padding:14px;margin:12px 0}.verified-score span,.verified-score strong,.verified-score small{display:block}.verified-score strong{font:800 25px Manrope;margin:3px 0}.verified-score small{color:#cbe9e4}.learning-review{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}.learning-review article{border:1px solid var(--line);border-radius:11px;padding:13px}.learning-review p{font-size:10px;color:var(--muted);min-height:62px}.learning-review small{font-size:9px}.learning-score{border-left:5px solid var(--teal);padding-left:9px}.learning-score strong,.learning-score span{display:block}.learning-score strong{font:800 25px Manrope}.learning-score span{font-size:10px;text-transform:uppercase;color:var(--muted)}
.leaderboard-hero{display:flex;justify-content:space-between;align-items:center;gap:35px;background:linear-gradient(135deg,#112f44,#087f6c);color:#fff;padding:42px;border-radius:23px;box-shadow:var(--shadow)}.leaderboard-hero h1{font:800 clamp(34px,4vw,55px)/1.05 Manrope;margin:7px 0}.leaderboard-hero p{max-width:820px;color:#d4ece8}.leaderboard-score{min-width:190px;text-align:center;padding:20px;background:#ffffff12;border:1px solid #ffffff25;border-radius:16px}.leaderboard-score span,.leaderboard-score strong,.leaderboard-score small{display:block}.leaderboard-score strong{font:800 45px Manrope}.leaderboard-toolbar{display:flex;gap:10px;align-items:end;margin:17px 0}.leaderboard-toolbar label{font-size:9px;color:var(--muted)}.leaderboard-toolbar select{display:block;margin-top:4px;min-width:260px;padding:9px;border:1px solid var(--line);border-radius:8px;background:#fff}.tag.warn{background:#fff0ce;color:#8d630e}.publish-panel{border:2px solid #7fcfbe;margin-bottom:17px}.publish-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}.publish-grid label{font-size:10px;color:var(--muted)}.publish-grid input{display:block;width:100%;margin-top:5px;padding:10px;border:1px solid var(--line);border-radius:8px}.consent{display:flex;gap:9px;align-items:flex-start;margin:16px 0;font-size:11px}.consent input{margin-top:2px}.leaderboard-table{margin-top:0}.leaderboard-table td strong{font:800 18px Manrope;color:var(--teal)}.leaderboard-table tr.podium{background:#fbfffd}.leaderboard-table tr.podium-1{background:#fff9e9}.scoring-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:18px}.scoring-grid li{margin:8px 0;color:var(--muted)}.case-study{margin-top:18px;background:linear-gradient(145deg,#fff,#edf8f5)}.case-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:16px 0}.case-grid div{padding:13px;background:#fff;border:1px solid var(--line);border-radius:10px}.case-grid b{color:var(--teal)}.case-grid p{font-size:10px;color:var(--muted);line-height:1.5}
@media(max-width:1100px){.topbar{padding:0 18px}.brand{min-width:200px}.model-badge{display:none}.score-cards{grid-template-columns:repeat(3,1fr)}.strategy-layout{grid-template-columns:1fr}.sticky{position:static}.challenge-grid{grid-template-columns:1fr 1fr}.saved-grid{grid-template-columns:1fr 1fr}.world-grid{grid-template-columns:1fr}.asset-detail{min-height:300px}}
@media(max-width:760px){.topbar{height:auto;flex-wrap:wrap;padding-top:9px}.topbar nav{order:3;width:100%;overflow:auto}.topbar nav button{padding:12px}.brand{flex:1}.hero{display:block;padding:29px}.hero-score{margin-top:20px}.hero-actions,.page-head{display:block}.hero-actions button,.page-head button{margin:4px 0}.mode-grid,.challenge-grid,.learning-grid,.results-grid{grid-template-columns:1fr}.provenance-strip{display:block}.provenance-strip span{display:block;margin:8px}.world-grid{display:block}.asset-map{height:420px}.asset-detail{margin-top:13px}.filters,.run-box{display:block}.filters input,.filters select,.run-box input{width:100%;margin:4px 0}.weight-grid,.control-grid{grid-template-columns:1fr}.event-row{grid-template-columns:1fr 1fr}.event-row select{grid-column:1/-1}.strategy-layout{display:block}.strategy-layout aside{margin-top:18px}.score-cards{grid-template-columns:1fr 1fr}.timeline-top{grid-template-columns:35px 75px 1fr 35px}.year-kpis{grid-template-columns:1fr 1fr}.round-columns{grid-template-columns:1fr}.saved-grid{grid-template-columns:1fr}.asset-table-wrap{overflow:auto}.asset-table-wrap table{min-width:800px}.map-label{font-size:12px!important}}
@media(max-width:1100px){.leaderboard-teaser{grid-template-columns:1fr 1fr}.leaderboard-teaser button{grid-column:1/-1;justify-self:start}.network-summary,.zone-impact-grid,.learning-review{grid-template-columns:repeat(3,1fr)}.case-grid{grid-template-columns:1fr 1fr}}
@media(max-width:760px){.leaderboard-teaser,.scoring-grid,.publish-grid,.case-grid{grid-template-columns:1fr}.leaderboard-hero{display:block;padding:28px}.leaderboard-score{margin-top:18px}.leaderboard-toolbar{align-items:stretch;flex-direction:column}.leaderboard-toolbar select{width:100%;min-width:0}.network-summary,.zone-impact-grid,.learning-review,.environment-strip{grid-template-columns:1fr 1fr}.learning-review p{min-height:0}}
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

