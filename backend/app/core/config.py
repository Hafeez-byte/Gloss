from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BACKEND_DIRECTORY = Path(__file__).resolve().parents[2]
PROJECT_DIRECTORY = BACKEND_DIRECTORY.parent


class Settings(BaseSettings):
    """Runtime settings loaded from local environment variables."""

    gemini_api_key: str | None = None
    database_url: str = "sqlite:///../database/gloss.db"
    cors_origins: str = "http://localhost:3000,http://localhost:3001"

    model_config = SettingsConfigDict(
        env_file=PROJECT_DIRECTORY / ".env",
        env_file_encoding="utf-8",
        env_prefix="GLOSS_",
        extra="ignore",
    )

    def resolved_database_url(self) -> str:
        """Resolve SQLite paths relative to the backend directory."""
        if not self.database_url.startswith("sqlite:///"):
            return self.database_url

        database_path = self.database_url.removeprefix("sqlite:///")
        return f"sqlite:///{(BACKEND_DIRECTORY / database_path).resolve()}"

    def allowed_origins(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
