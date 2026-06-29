from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="KNOCKBLOCK_", env_file=".env", extra="ignore")

    environment: str = "development"
    database_url: str = "sqlite+aiosqlite:///./runtime/knockblock.db"
    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:3000"])
    renderer_url: str = "http://localhost:8001"
    log_level: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    return Settings()
