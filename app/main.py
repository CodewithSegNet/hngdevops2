"""FastAPI application entry point."""

import sys
from pathlib import Path

# Ensure the project root is on sys.path so `app.*` imports always resolve.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi import FastAPI

from app.routes import router

app = FastAPI(
    title="Simple Service API",
    description="A clean service-layer FastAPI project.",
    version="1.0.0",
)

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
