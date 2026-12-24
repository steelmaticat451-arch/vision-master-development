from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from vision.project_intelligence import (
    get_module_status,
    get_project_summary,
    update_module_status,
)

app = FastAPI(
    title="Vision AI",
    description="Project intelligence API for Abdul Amin AI Artist Studio",
    version="0.1.0",
)


class ModuleStatusUpdate(BaseModel):
    module: str
    status: str


@app.get("/")
def home():
    return {
        "name": "Vision AI",
        "status": "online",
        "version": "0.1.0",
    }


@app.get("/api/v1/status")
def module_status():
    return get_module_status()


@app.get("/api/v1/summary")
def project_summary():
    return get_project_summary()


@app.post("/api/v1/modules/update")
def update_status(request: ModuleStatusUpdate):
    try:
        return update_module_status(
            request.module,
            request.status,
        )
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )
