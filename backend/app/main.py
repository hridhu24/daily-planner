import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.health import router as health_router
from backend.app.core.config import settings
from backend.app.core.logging_config import setup_logging

from contextlib import asynccontextmanager


setup_logging(settings.app_debug)

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Daily Planner API is starting.")
    yield
    logger.info("Daily Planner API is shutting down.")
    
app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    debug=settings.app_debug,
    description="Personal Daily Planner API",
)

# Allow requests from the local React development server.
allowed_origins = [
    f"http://localhost:{settings.frontend_port}",
    f"http://127.0.0.1:{settings.frontend_port}",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event():
    logger.info("Daily Planner API is starting.")


@app.get("/")
def root():
    """Return basic API information."""
    logger.info("Root endpoint accessed.")

    return {
        "message": "Welcome to Daily Planner API",
        "app_name": settings.app_name,
        "version": "1.0.0",
    }


app.include_router(
    health_router,
    prefix=settings.api_v1_prefix,
)
