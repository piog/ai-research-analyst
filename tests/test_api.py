from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_healthcheck() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_run_research_endpoint() -> None:
    response = client.post(
        "/research/run",
        json={
            "collection_name": "api-brief",
            "query": "enterprise RAG agents evaluation workflow",
        },
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["deduplicated_count"] == 4
    assert payload["report"]["claims"]
