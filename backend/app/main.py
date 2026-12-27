from fastapi import FastAPI

from backend.app.api.health import router as health_router
from backend.app.core.config import settings


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    debug=settings.app_debug,
    description="Personal Daily Planner API",
)


@app.get("/")
def root():
    """Return basic API information."""
    return {
        "message": "Welcome to Daily Planner API",
        "app_name": settings.app_name,
        "version": "1.0.0",
    }


app.include_router(
    health_router,
    prefix=settings.api_v1_prefix,
)
