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
