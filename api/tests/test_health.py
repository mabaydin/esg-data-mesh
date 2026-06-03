from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_emissions_endpoint():
    response = client.get("/emissions")
    assert response.status_code == 200
    assert len(response.json()["totals"]) == 3
