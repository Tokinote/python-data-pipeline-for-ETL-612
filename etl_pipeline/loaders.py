import abc
from typing import Any, Dict, Iterable

from etl_pipeline.utils.logger import get_logger
from etl_pipeline.exceptions import LoadError

logger = get_logger(__name__)


class BaseLoader(abc.ABC):
    """Abstract base class for data loaders."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config

    @abc.abstractmethod
    def load(self, records: Iterable[Dict[str, Any]]) -> int:
        """Load records into the target destination and return the number of records loaded."""
        pass


class DatabaseLoader(BaseLoader):
    """Loads records into a database table."""
    
    def __init__(self, config: Dict[str, Any], connection: Any):
        super().__init__(config)
        self.connection = connection

    def load(self, records: Iterable[Dict[str, Any]]) -> int:
        table = self.config.get("table")
        if not table:
            raise LoadError("Target table not specified in config")
        
        logger.info(f"Loading data into table {table}")
        count = 0
        try:
            for record in records:
                self.connection.insert(table, record)
                count += 1
            self.connection.commit()
            logger.info(f"Successfully loaded {count} records into {table}")
            return count
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Load failed for table {table}: {e}")
            raise LoadError(f"Database load failed: {e}") from e


class S3Loader(BaseLoader):
    """Loads records into an AWS S3 bucket as JSON lines."""
    
    def __init__(self, config: Dict[str, Any], connection: Any):
        super().__init__(config)
        self.connection = connection

    def load(self, records: Iterable[Dict[str, Any]]) -> int:
        bucket = self.config.get("bucket")
        key = self.config.get("key")
        
        if not bucket or not key:
            raise LoadError("Bucket or key not specified for S3Loader")
            
        logger.info(f"Uploading data to s3://{bucket}/{key}")
        try:
            count = self.connection.upload_records(bucket, key, records)
            logger.info(f"Successfully uploaded {count} records to S3")
            return count
        except Exception as e:
            logger.error(f"Failed to load data to S3: {e}")
            raise LoadError(f"S3 load failed: {e}") from e
