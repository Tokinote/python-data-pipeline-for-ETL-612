from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseConfig(BaseSettings):
    host: str = "localhost"
    port: int = 5432
    username: str = "postgres"
    password: str = ""
    name: str = "etl_db"

    model_config = SettingsConfigDict(
        env_prefix="db_", 
        env_file=".env", 
        extra="ignore"
    )


class AppConfig(BaseSettings):
    environment: str = "development"
    log_level: str = "INFO"
    batch_size: int = 1000

    db: DatabaseConfig = DatabaseConfig()

    model_config = SettingsConfigDict(
        env_file=".env", 
        extra="ignore"
    )


# Global configuration instance
settings = AppConfig()
