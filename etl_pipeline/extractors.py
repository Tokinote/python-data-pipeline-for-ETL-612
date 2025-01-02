from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from .utils.logger import get_logger

logger = get_logger(__name__)

class BaseExtractor(ABC):
    """Abstract base class for all data extractors."""
    def __init__(self, config: Dict[str, Any]):
        self.config = config

    @abstractmethod
    def extract(self) -> List[Dict[str, Any]]:
        """Extract data from the source and return a list of records."""
        pass

class DatabaseExtractor(BaseExtractor):
    """Extracts data from a SQL database."""
    def __init__(self, config: Dict[str, Any], connection):
        super().__init__(config)
        self.connection = connection

    def extract(self) -> List[Dict[str, Any]]:
        query = self.config.get("query")
        if not query:
            raise ValueError("DatabaseExtractor requires a 'query' in config.")
        logger.info(f"Extracting data from database using query: {query}")
        return self.connection.execute(query)

class APIExtractor(BaseExtractor):
    """Extracts data from a REST API."""
    def __init__(self, config: Dict[str, Any], api_client):
        super().__init__(config)
        self.api_client = api_client

    def extract(self) -> List[Dict[str, Any]]:
        endpoint = self.config.get("endpoint")
        params = self.config.get("params", {})
        if not endpoint:
            raise ValueError("APIExtractor requires an 'endpoint' in config.")
        logger.info(f"Extracting data from API endpoint: {endpoint}")
        return self.api_client.get(endpoint, params=params)

class S3Extractor(BaseExtractor):
    """Extracts data from an S3 bucket."""
    def __init__(self, config: Dict[str, Any], s3_client):
        super().__init__(config)
        self.s3_client = s3_client

    def extract(self) -> List[Dict[str, Any]]:
        bucket = self.config.get("bucket")
        prefix = self.config.get("prefix")
        if not bucket or not prefix:
            raise ValueError("S3Extractor requires 'bucket' and 'prefix' in config.")
        logger.info(f"Extracting data from S3 bucket: {bucket}/{prefix}")
        return self.s3_client.fetch_objects(bucket, prefix)
