"""Configuration settings."""
from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Speaker Service"
    environment: str = "development"
    database_url: str = "postgresql+asyncpg://transcription:transcription@localhost:5432/transcription_engine"
    celery_broker_url: str = "redis://localhost:6379/1"
    similarity_threshold: float = 0.75
    top_k_matches: int = 5
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings() -> Settings:
    return Settings()
