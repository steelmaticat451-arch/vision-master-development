import pytest
from fastapi.testclient import TestClient

from vision.main import app
from vision.project_intelligence import PROJECT_MODULES

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_project_modules():
    original = PROJECT_MODULES.copy()
    yield
    PROJECT_MODULES.clear()
    PROJECT_MODULES.update(original)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "Vision AI"
    assert response.json()["status"] == "online"


def test_module_status_endpoint():
    response = client.get("/api/v1/status")
    assert response.status_code == 200
    assert "vision" in response.json()


def test_project_summary_endpoint():
    response = client.get("/api/v1/summary")
    assert response.status_code == 200
    assert response.json()["project"] == "Abdul Amin AI Artist Studio"


def test_update_module_status_endpoint():
    response = client.post(
        "/api/v1/modules/update",
        json={"module": "genesis", "status": "in_progress"},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "in_progress"


def test_update_unknown_module_returns_400():
    response = client.post(
        "/api/v1/modules/update",
        json={"module": "unknown", "status": "planned"},
    )
    assert response.status_code == 400


def test_update_invalid_status_returns_400():
    response = client.post(
        "/api/v1/modules/update",
        json={"module": "vision", "status": "finished"},
    )
    assert response.status_code == 400
