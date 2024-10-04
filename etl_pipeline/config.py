import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import BaseModel

class DatabaseConfig(BaseModel):
    host: str = "localhost"
    port: int = 5432
    user: str = "postgres"
    password: str = "postgres"
    db_name: str = "etl_db"

class APIConfig(BaseModel):
    base_url: str = "https://api.example.com/v1"
    api_key: str = ""
    timeout: int = 30
    retry_attempts: int = 3

class AppSettings(BaseSettings):
    environment: str = "development"
    log_level: str = "INFO"
    batch_size: int = 1000
    
    db: DatabaseConfig = DatabaseConfig()
    api: APIConfig = APIConfig()

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__"
    )

# Global settings instance to be imported across the pipeline
settings = AppSettings()
