import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class PipelineSettings(BaseSettings):
    """Core configuration settings for the ETL-612 pipeline."""
    
    project_name: str = "ETL-612 Pipeline"
    environment: str = "development"
    log_level: str = "INFO"
    
    # Database Configuration
    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str = "postgres"
    db_password: str = ""
    db_name: str = "etl_db"
    
    # Data Paths
    input_dir: str = "./data/input"
    output_dir: str = "./data/output"
    archive_dir: str = "./data/archive"
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    @property
    def database_url(self) -> str:
        """Construct the database URL from components."""
        return f"postgresql://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"


# Global settings instance
settings = PipelineSettings()
