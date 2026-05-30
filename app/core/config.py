from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "AI-Native Messaging Platform"
    environment: str = "local"
    debug: bool = False

    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/ai_messaging"
    database_echo: bool = False
    auto_create_tables: bool = False

    redis_url: str = "redis://localhost:6379/0"

    minio_endpoint: str = "localhost:9000"
    minio_access_key: str = "minioadmin"
    minio_secret_key: str = "minioadmin"
    minio_secure: bool = False
    minio_bucket: str = "conversation-files"

    llm_provider: str = "local"
    llm_model: str = "qwen3-8b-instruct"
    embedding_model: str = "bge-m3"
    embedding_dimensions: int = 1024

    max_upload_mb: int = Field(default=25, ge=1, le=512)


@lru_cache
def get_settings() -> Settings:
    return Settings()
