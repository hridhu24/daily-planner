
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central application configuration."""

    app_name: str = "Daily Planner"
    app_env: str = "development"
    app_debug: bool = True
    app_timezone: str = "Asia/Kolkata"

    backend_host: str = "127.0.0.1"
    backend_port: int = 8000

    frontend_port: int = 5173

    api_v1_prefix: str = "/api/v1"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


settings = Settings()
