import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

class Config:
    """Base configuration class for ETL-612 pipeline."""
    
    # Database settings
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "5432"))
    DB_USER = os.getenv("DB_USER", "postgres")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "etl_db")
    
    # API settings
    API_BASE_URL = os.getenv("API_BASE_URL", "https://api.example.com/v1")
    API_KEY = os.getenv("API_KEY", "")
    
    # Pipeline settings
    BATCH_SIZE = int(os.getenv("BATCH_SIZE", "1000"))
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    OUTPUT_DIR = os.getenv("OUTPUT_DIR", "./data/output")

config = Config()
