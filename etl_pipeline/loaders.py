import abc
import logging
from typing import Any, Dict, List

from etl_pipeline.connections.database import DatabaseConnection
from etl_pipeline.connections.s3 import S3Client
from etl_pipeline.exceptions import LoadError

logger = logging.getLogger(__name__)


class BaseLoader(abc.ABC):
    """Abstract base class for all data loaders."""

    @abc.abstractmethod
    def load(self, data: List[Dict[str, Any]], target: str) -> None:
        """Load data into the target system."""
        pass


class DatabaseLoader(BaseLoader):
    """Loads records into a database table."""

    def __init__(self, connection: DatabaseConnection):
        self.connection = connection

    def load(self, data: List[Dict[str, Any]], target: str) -> None:
        if not data:
            logger.warning("No data provided to load into database.")
            return
            
        logger.info(f"Loading {len(data)} records into table '{target}'")
        try:
            self.connection.insert_many(target, data)
            logger.debug(f"Successfully loaded {len(data)} records into '{target}'.")
        except Exception as e:
            logger.error(f"Database load failed: {e}")
            raise LoadError(f"Failed to load into DB table {target}: {e}") from e


class S3Loader(BaseLoader):
    """Loads records into an Amazon S3 bucket."""

    def __init__(self, s3_client: S3Client):
        self.s3_client = s3_client

    def load(self, data: List[Dict[str, Any]], target: str) -> None:
        if not data:
            logger.warning("No data provided to upload to S3.")
            return
            
        logger.info(f"Uploading {len(data)} records to S3 path '{target}'")
        try:
            self.s3_client.upload_json(data, target)
            logger.debug(f"Successfully uploaded {len(data)} records to S3.")
        except Exception as e:
            logger.error(f"S3 load failed: {e}")
            raise LoadError(f"Failed to upload to S3 path {target}: {e}") from e
