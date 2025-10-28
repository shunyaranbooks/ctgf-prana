import json, sys, os
from fastapi.testclient import TestClient
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_ingest_and_predict():
    payload = {
        "feel":["open","restless"],
        "energy":6,
        "sleep_h":6.5,
        "admire":["X runs quiet labs"],
        "jealous":["Z gets invited often"],
        "ignore":["admin politics"],
        "fascinations":["option entropy"],
        "disappointments":["meeting sprawl"],
        "values":["learning","service","integrity"],
        "micro_acts":["90m_deep_work","helped_student"],
        "context":{"place":"campus","social":"medium"}
    }
    r = client.post("/ctgf/ingest", json=payload)
    assert r.status_code == 200
    r2 = client.post("/ctgf/predict")
    assert r2.status_code == 200
    data = r2.json()
    assert "cards" in data and len(data["cards"]) >= 3
