"""
ArogyaGraph AI - Application Configuration
Loaded from environment variables with fallback defaults.
"""

import os
from typing import List
from pydantic import BaseModel


class Settings(BaseModel):
    PROJECT_NAME: str = os.getenv("PROJECT_NAME", "ArogyaGraph AI")
    PROJECT_VERSION: str = os.getenv("PROJECT_VERSION", "1.0.0")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = os.getenv("DEBUG", "True").lower() in ("true", "1")
    API_V1_STR: str = os.getenv("API_V1_STR", "/api/v1")

    HOST: str = os.getenv("HOST", "127.0.0.1")
    PORT: int = int(os.getenv("PORT", "8000"))
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:8000",
        "http://localhost:8000",
        "*"
    ]

    # Database Configuration (SQLite default with support for PostgreSQL)
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./data/arogyagraph.db")

    # ML & GNN Settings
    MODEL_WEIGHTS_PATH: str = os.getenv("MODEL_WEIGHTS_PATH", "./models/hetero_gnn_weights.pt")
    EMBEDDING_DIM: int = int(os.getenv("EMBEDDING_DIM", "64"))
    GNN_NUM_HOPS: int = int(os.getenv("GNN_NUM_HOPS", "3"))
    DEVICE: str = os.getenv("DEVICE", "cpu")

    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-insecure-secret-key-change-in-production")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440"))

    # Clinical Defaults
    DEFAULT_FIBER_MIN_G: float = float(os.getenv("DEFAULT_FIBER_MIN_G", "35.0"))
    DEFAULT_SODIUM_MAX_MG: float = float(os.getenv("DEFAULT_SODIUM_MAX_MG", "1500.0"))
    DEFAULT_CALORIE_DEFICIT_PCT: float = float(os.getenv("DEFAULT_CALORIE_DEFICIT_PCT", "0.12"))


settings = Settings()
