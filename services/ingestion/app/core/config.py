from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    host: str = "0.0.0.0"
    port: int = 8005
    log_level: str = "INFO"
    embedding_url: str = "http://embedding:8001"
    retrieval_url: str = "http://retrieval:8002"
    chunk_size: int = 512
    chunk_overlap: int = 100


@lru_cache
def get_settings() -> Settings:
    return Settings()
