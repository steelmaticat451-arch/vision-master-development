from datetime import datetime, timezone
from typing import Dict, List


PROJECT_MODULES = {
    "vision": "in_progress",
    "genesis": "planned",
    "alchemist": "planned",
    "voice_signature": "planned",
    "avatar_engine": "planned",
}


def get_module_status() -> Dict[str, str]:
    """Return the current recorded status of each project module."""
    return PROJECT_MODULES.copy()


def update_module_status(module: str, status: str) -> dict:
    """Update a module's recorded development status."""

    allowed_statuses = {
        "concept",
        "planned",
        "in_progress",
        "implemented",
        "tested",
        "verified",
    }

    if module not in PROJECT_MODULES:
        raise ValueError("Unknown project module")

    if status not in allowed_statuses:
        raise ValueError("Invalid development status")

    PROJECT_MODULES[module] = status

    return {
        "module": module,
        "status": status,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }


def get_project_summary() -> dict:
    """Generate a summary of recorded project progress."""

    statuses = get_module_status()

    return {
        "project": "Abdul Amin AI Artist Studio",
        "modules": statuses,
        "total_modules": len(statuses),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
