import logging
from abc import ABC, abstractmethod
from typing import Any, Dict, List

from etl_pipeline.connections.database import DatabaseConnection
from etl_pipeline.connections.s3 import S3Connection
from etl_pipeline.exceptions import LoadError

logger = logging.getLogger(__name__)


class BaseLoader(ABC):
    """Abstract base class for all data loaders."""
    
    @abstractmethod
    def load(self, data: List[Dict[str, Any]], *args, **kwargs) -> None:
        """Load a list of dictionaries into the target system."""
        pass


class DatabaseLoader(BaseLoader):
    """Loads data into a SQL database."""
    
    def __init__(self, connection: DatabaseConnection):
        self.connection = connection

    def load(self, data: List[Dict[str, Any]], table_name: str) -> None:
        if not data:
            logger.warning("No data provided to load into database.")
            return

        logger.info(f"Loading {len(data)} records into table '{table_name}'")
        try:
            self.connection.insert_many(table_name, data)
        except Exception as e:
            logger.error(f"Failed to load data into database: {e}")
            raise LoadError(f"Database load failed: {e}")


class S3Loader(BaseLoader):
    """Loads data into AWS S3 as JSON."""
    
    def __init__(self, connection: S3Connection):
        self.connection = connection

    def load(self, data: List[Dict[str, Any]], bucket: str, key: str) -> None:
        if not data:
            logger.warning("No data provided to load into S3.")
            return

        logger.info(f"Loading {len(data)} records into S3 bucket '{bucket}', key '{key}'")
        try:
            self.connection.write_json(data, bucket, key)
        except Exception as e:
            logger.error(f"Failed to load data into S3: {e}")
            raise LoadError(f"S3 load failed: {e}")
