import pytest

from vision.project_intelligence import (
    PROJECT_MODULES,
    get_module_status,
    get_project_summary,
    update_module_status,
)


@pytest.fixture(autouse=True)
def reset_project_modules():
    original = PROJECT_MODULES.copy()
    yield
    PROJECT_MODULES.clear()
    PROJECT_MODULES.update(original)


def test_get_module_status_returns_all_modules():
    statuses = get_module_status()
    assert "vision" in statuses
    assert "genesis" in statuses
    assert statuses["vision"] == "in_progress"


def test_get_module_status_returns_copy():
    statuses = get_module_status()
    statuses["vision"] = "changed"
    assert PROJECT_MODULES["vision"] == "in_progress"


def test_update_module_status_updates_known_module():
    result = update_module_status("genesis", "in_progress")
    assert result["module"] == "genesis"
    assert result["status"] == "in_progress"
    assert PROJECT_MODULES["genesis"] == "in_progress"


def test_update_module_status_rejects_unknown_module():
    with pytest.raises(ValueError, match="Unknown project module"):
        update_module_status("unknown", "planned")


def test_update_module_status_rejects_invalid_status():
    with pytest.raises(ValueError, match="Invalid development status"):
        update_module_status("vision", "finished")


def test_project_summary_contains_modules():
    summary = get_project_summary()
    assert summary["project"] == "Abdul Amin AI Artist Studio"
    assert summary["total_modules"] == len(PROJECT_MODULES)
    assert summary["modules"] == PROJECT_MODULES
    assert "timestamp" in summary
