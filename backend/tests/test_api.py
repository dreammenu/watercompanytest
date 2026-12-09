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
    assert health["version"] == "0.7.0"
    config = client.get("/api/config").json()
    assert config["asset_count"] == 141
    assert len(config["challenges"]) == 3
    assets = client.get("/api/assets").json()
    assert assets["count"] == 141
    assert "condition" not in assets["items"][0]
    assert "estimated_condition" in assets["items"][0]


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


def test_scenario_comparison():
    a = sandbox_payload("Maintain", 1)
    b = sandbox_payload("Replace", 2)
    b["interventions"] = [{"asset_id": "SWW-0001", "action": "replace", "year": 1, "priority": 5}]
    result = client.post("/api/compare", json={"scenarios": [a, b]})
    assert result.status_code == 200
    body = result.json()
    assert len(body["items"]) == 2
    assert body["winner"] in {"Maintain", "Replace"}

