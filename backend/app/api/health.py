from fastapi import APIRouter

from backend.app.core.config import settings


router = APIRouter()


@router.get("/health", tags=["Health"])
def health_check():
    """Check whether the API is running."""
    return {
        "status": "healthy",
        "app_name": settings.app_name,
    }
