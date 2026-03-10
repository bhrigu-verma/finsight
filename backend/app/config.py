"""
FinSight India — Application Configuration.

All configuration is loaded from environment variables via pydantic-settings.
See .env.example for all available options.
"""

from functools import lru_cache
from typing import Literal

from pydantic import Field, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # --- App ---
    app_name: str = "FinSight"
    app_env: Literal["development", "staging", "production"] = "development"
    debug: bool = True
    log_level: str = "INFO"
    secret_key: str = "change-me-in-production"

    # --- Database ---
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "finsight"
    postgres_user: str = "finsight"
    postgres_password: str = "finsight_dev_password"

    @computed_field  # type: ignore[misc]
    @property
    def database_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @computed_field  # type: ignore[misc]
    @property
    def database_url_sync(self) -> str:
        return (
            f"postgresql://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    # --- Redis ---
    redis_url: str = "redis://localhost:6379/0"

    # --- Qdrant ---
    qdrant_host: str = "localhost"
    qdrant_port: int = 6333
    qdrant_url: str = "http://localhost:6333"

    # --- MinIO ---
    minio_url: str = "http://localhost:9000"
    minio_root_user: str = "finsight"
    minio_root_password: str = "finsight_minio_password"
    minio_bucket: str = "finsight-reports"

    # --- API Keys ---
    alpha_vantage_api_key: str = "demo"
    news_api_key: str = ""
    openai_api_key: str = ""

    # --- AI/ML ---
    ai_mode: Literal["mock", "local", "remote"] = "mock"
    vllm_url: str = "http://localhost:8000/v1"
    sentiment_model_path: str = "ProsusAI/finbert"
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"

    # --- Auth ---
    jwt_secret_key: str = "change-me-jwt-secret"
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 30
    jwt_refresh_token_expire_days: int = 7

    # --- Celery ---
    celery_broker_url: str = "redis://localhost:6379/1"
    celery_result_backend: str = "redis://localhost:6379/2"

    # --- Feature Flags ---
    enable_real_time_streaming: bool = True
    enable_sentiment_analysis: bool = True
    enable_llm_reports: bool = True
    enable_anomaly_detection: bool = True

    # --- Rate Limiting ---
    rate_limit_free: str = "100/hour"
    rate_limit_pro: str = "1000/hour"
    rate_limit_premium: str = "5000/hour"

    # --- CORS ---
    cors_origins: list[str] = [
        "http://localhost:3000",
        "http://localhost:80",
        "http://localhost",
    ]

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"

    @property
    def is_development(self) -> bool:
        return self.app_env == "development"


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


# Module-level settings instance for convenient imports
settings = get_settings()
