from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    host: str = "0.0.0.0"
    port: int = 8002
    log_level: str = "INFO"
    qdrant_host: str = "qdrant"
    qdrant_port: int = 6333
    collection_name: str = "default"
    vector_size: int = 384  # all-MiniLM-L6-v2


@lru_cache
def get_settings() -> Settings:
    return Settings()
