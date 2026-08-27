import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "HealthAgent API"
    VERSION: str = "0.1.0"
    
    # Database
    DATABASE_URL: str = "postgresql://healthagent:password@localhost:5432/healthagent"
    
    # Auth
    SECRET_KEY: str = "your-super-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    
    # API Keys
    GROQ_API_KEY: str = ""
    
    # Vector DB
    QDRANT_URL: str = "http://localhost:6333"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
