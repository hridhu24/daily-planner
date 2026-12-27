from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from backend.app.core.config import settings
from backend.app.core.database import get_db


router = APIRouter()


@router.get("/health", tags=["Health"])
def health_check():
    """Check whether the API is running."""
    return {
        "status": "healthy",
        "app_name": settings.app_name,
    }


@router.get("/health/database", tags=["Health"])
def database_health(db: Session = Depends(get_db)):
    """Check whether the database is accessible."""
    try:
        db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "connected",
        }
    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable",
        )