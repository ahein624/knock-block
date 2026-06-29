from fastapi.testclient import TestClient

from knockblock_backend.main import app


def test_system_health() -> None:
    with TestClient(app) as client:
        response = client.get("/api/system")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_list_scene() -> None:
    with TestClient(app) as client:
        created = client.post(
            "/api/scenes",
            json={"title": "ON CALL", "subtitle": "Back at 2 PM", "theme": "danger"},
        )
        listed = client.get("/api/scenes")
    assert created.status_code == 201
    assert listed.status_code == 200
    assert any(scene["title"] == "ON CALL" for scene in listed.json())
