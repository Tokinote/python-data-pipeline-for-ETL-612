from pydantic_settings import BaseSettings, SettingsConfigDict


class PipelineConfig(BaseSettings):
    """Configuration for the ETL-612 pipeline."""

    environment: str = "development"
    debug: bool = False

    # Database / Data Source configs
    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str = "postgres"
    db_password: str = ""
    db_name: str = "etl_db"

    # Pipeline specific configs
    batch_size: int = 1000
    max_retries: int = 3

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="ETL_"
    )


def get_config() -> PipelineConfig:
    """Returns the loaded pipeline configuration."""
    return PipelineConfig()


# Global config instance
settings = get_config()
