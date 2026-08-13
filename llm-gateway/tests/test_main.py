from fastapi.testclient import TestClient

from llm_gateway.main import app

client = TestClient(app)


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"


def test_openapi_docs_available():
    r = client.get("/openapi.json")
    assert r.status_code == 200
    title = r.json()["info"]["title"].lower()
    assert "llm" in title and "gateway" in title
