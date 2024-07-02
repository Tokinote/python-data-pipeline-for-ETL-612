import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from a .env file if it exists
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

class Settings:
    """Application configuration settings."""
    
    # Database Configuration
    DB_HOST = os.getenv("ETL_DB_HOST", "localhost")
    DB_PORT = int(os.getenv("ETL_DB_PORT", "5432"))
    DB_USER = os.getenv("ETL_DB_USER", "postgres")
    DB_PASSWORD = os.getenv("ETL_DB_PASSWORD", "")
    DB_NAME = os.getenv("ETL_DB_NAME", "etl_pipeline")
    
    # API Configuration
    API_BASE_URL = os.getenv("ETL_API_BASE_URL", "https://api.example.com/v1")
    API_KEY = os.getenv("ETL_API_KEY", "")
    API_TIMEOUT = int(os.getenv("ETL_API_TIMEOUT", "30"))
    
    # Pipeline Configuration
    BATCH_SIZE = int(os.getenv("ETL_BATCH_SIZE", "1000"))
    LOG_LEVEL = os.getenv("ETL_LOG_LEVEL", "INFO")
    OUTPUT_DIR = os.getenv("ETL_OUTPUT_DIR", "./output")

settings = Settings()
