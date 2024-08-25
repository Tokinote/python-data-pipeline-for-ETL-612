from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class PipelineConfig(BaseSettings):
    """Main configuration model for the ETL-612 pipeline."""
    
    # General Settings
    environment: str = Field(default="development", alias="ETL_ENV")
    log_level: str = Field(default="INFO", alias="ETL_LOG_LEVEL")
    
    # Database Connection Settings
    db_host: str = Field(default="localhost", alias="DB_HOST")
    db_port: int = Field(default=5432, alias="DB_PORT")
    db_user: str = Field(default="postgres", alias="DB_USER")
    db_password: str = Field(default="", alias="DB_PASSWORD")
    db_name: str = Field(default="etl_db", alias="DB_NAME")
    
    # External API Settings
    api_key: str = Field(default="", alias="API_KEY")
    api_base_url: str = Field(default="https://api.example.com/v1", alias="API_BASE_URL")
    api_timeout_seconds: int = Field(default=30, alias="API_TIMEOUT")
    
    # Pipeline Execution Settings
    batch_size: int = Field(default=1000, alias="ETL_BATCH_SIZE")
    max_retries: int = Field(default=3, alias="ETL_MAX_RETRIES")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    @property
    def database_url(self) -> str:
        """Construct the database connection string."""
        return f"postgresql://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"


# Instantiate a global configuration object to be imported across the pipeline
settings = PipelineConfig()
