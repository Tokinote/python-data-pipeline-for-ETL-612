import os
from dataclasses import dataclass

@dataclass
class PipelineConfig:
    """Base configuration for the ETL pipeline."""
    env: str = os.getenv("ETL_ENV", "development")
    batch_size: int = int(os.getenv("ETL_BATCH_SIZE", "1000"))
    log_level: str = os.getenv("ETL_LOG_LEVEL", "INFO")
    
    @property
    def is_production(self) -> bool:
        return self.env.lower() == "production"

# Global configuration instance
config = PipelineConfig()
