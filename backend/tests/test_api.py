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
