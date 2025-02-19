from abc import ABC, abstractmethod
from typing import Any, Dict, List
import logging

logger = logging.getLogger(__name__)


class BaseLoader(ABC):
    """Abstract base class for all data loaders."""

    def __init__(self, config: Dict[str, Any]) -> None:
        self.config = config

    @abstractmethod
    def load(self, data: List[Dict[str, Any]]) -> bool:
        """Load data into the target destination. Returns True if successful."""
        pass


class DatabaseLoader(BaseLoader):
    """Loads records into a SQL Database."""

    def __init__(self, config: Dict[str, Any], connection: Any) -> None:
        super().__init__(config)
        self.connection = connection

    def load(self, data: List[Dict[str, Any]]) -> bool:
        table = self.config.get("target_table")
        if not table:
            raise ValueError("Target table not specified in database loader config")
        
        if not data:
            logger.warning("No data provided to DatabaseLoader. Skipping.")
            return False

        logger.info(f"Loading {len(data)} records into {table}")
        # TODO: Implement batch insert logic
        return True


class S3Loader(BaseLoader):
    """Loads records into an AWS S3 bucket as JSON or CSV."""

    def __init__(self, config: Dict[str, Any], s3_client: Any) -> None:
        super().__init__(config)
        self.s3_client = s3_client

    def load(self, data: List[Dict[str, Any]]) -> bool:
        bucket = self.config.get("bucket")
        key = self.config.get("key")
        
        if not bucket or not key:
            raise ValueError("Bucket and key must be specified in S3 loader config")

        if not data:
            logger.warning("No data provided to S3Loader. Skipping.")
            return False

        logger.info(f"Uploading {len(data)} records to s3://{bucket}/{key}")
        # TODO: Implement serialization and upload logic
        return True
