
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central application configuration."""

    app_name: str = "Daily Planner"
    app_env: str = "development"
    app_debug: bool = True
    app_timezone: str = "Asia/Kolkata"

    backend_host: str = "127.0.0.1"
    backend_port: int = 8000

    database_host: str = "localhost"
    database_port: int = 3306
    database_name: str = "daily_planner"
    database_user: str = "root"
    database_password: str = ""

    frontend_port: int = 5173

    api_v1_prefix: str = "/api/v1"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    @property
    def database_url(self) -> str:
        return (
            f"mysql+pymysql://{self.database_user}:"
            f"{self.database_password}@"
            f"{self.database_host}:"
            f"{self.database_port}/"
            f"{self.database_name}"
        )


settings = Settings()
