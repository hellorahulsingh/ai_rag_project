from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    host: str = "0.0.0.0"
    port: int = 8006
    log_level: str = "INFO"
    embedding_url: str = "http://embedding:8001"
    retrieval_url: str = "http://retrieval:8002"
    rerank_url: str = "http://rerank:8004"
    generation_url: str = "http://generation:8003"
    retrieve_top_k: int = 20
    rerank_top_k: int = 5


@lru_cache
def get_settings() -> Settings:
    return Settings()
