import logging
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

from etl_pipeline.connections.database import DatabaseConnection
from etl_pipeline.connections.api import ApiConnection
from etl_pipeline.connections.s3 import S3Connection
from etl_pipeline.exceptions import ExtractionError

logger = logging.getLogger(__name__)


class BaseExtractor(ABC):
    """Abstract base class for all data extractors."""
    
    @abstractmethod
    def extract(self, *args, **kwargs) -> List[Dict[str, Any]]:
        """Extract data and return as a list of dictionaries."""
        pass


class DatabaseExtractor(BaseExtractor):
    """Extracts data from a SQL database."""
    
    def __init__(self, connection: DatabaseConnection):
        self.connection = connection

    def extract(self, query: str) -> List[Dict[str, Any]]:
        logger.info(f"Extracting data using query: {query}")
        try:
            return self.connection.execute_query(query)
        except Exception as e:
            logger.error(f"Failed to extract from database: {e}")
            raise ExtractionError(f"Database extraction failed: {e}")


class ApiExtractor(BaseExtractor):
    """Extracts data from a REST API."""
    
    def __init__(self, connection: ApiConnection):
        self.connection = connection

    def extract(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        logger.info(f"Extracting data from API endpoint: {endpoint}")
        try:
            response = self.connection.get(endpoint, params=params)
            if isinstance(response, list):
                return response
            return response.get("data", [])
        except Exception as e:
            logger.error(f"Failed to extract from API: {e}")
            raise ExtractionError(f"API extraction failed: {e}")


class S3Extractor(BaseExtractor):
    """Extracts data from AWS S3."""
    
    def __init__(self, connection: S3Connection):
        self.connection = connection

    def extract(self, bucket: str, key: str) -> List[Dict[str, Any]]:
        logger.info(f"Extracting data from S3 bucket '{bucket}', key '{key}'")
        try:
            data = self.connection.read_json(bucket, key)
            if not isinstance(data, list):
                return [data]
            return data
        except Exception as e:
            logger.error(f"Failed to extract from S3: {e}")
            raise ExtractionError(f"S3 extraction failed: {e}")
