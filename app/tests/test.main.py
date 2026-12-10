
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["project"] == "AWS DevOps Platform"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_services():
    response = client.get("/services")
    assert response.status_code == 200
    assert len(response.json()["services"]) > 0
