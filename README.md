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
