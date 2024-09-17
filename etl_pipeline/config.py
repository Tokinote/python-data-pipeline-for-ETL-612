from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration loaded from environment variables."""
    
    environment: str = "development"
    log_level: str = "INFO"
    
    # Database Configuration
    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str = "postgres"
    db_password: str = ""
    db_name: str = "etl_db"
    
    # API Configuration
    api_key: str = ""
    api_base_url: str = "https://api.example.com/v1"
    api_timeout: int = 30
    
    # Pipeline Specifics
    batch_size: int = 1000
    max_retries: int = 3

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        env_prefix="ETL_"
    )


settings = Settings()
