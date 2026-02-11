from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    host: str = "0.0.0.0"
    port: int = 8007
    rag_url: str = "http://rag_orchestration:8006"


@lru_cache
def get_settings() -> Settings:
    return Settings()
