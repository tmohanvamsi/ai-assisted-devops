from fastapi.testclient import TestClient

from app.src.app import app

client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_predict_placeholder():
    resp = client.get("/predict", params={"text": "hello"})
    assert resp.status_code == 200
    assert resp.json()["prediction"] == "todo"
