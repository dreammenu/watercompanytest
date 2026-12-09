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

