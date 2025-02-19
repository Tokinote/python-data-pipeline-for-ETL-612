from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
import logging

logger = logging.getLogger(__name__)


class BaseExtractor(ABC):
    """Abstract base class for all data extractors."""

    def __init__(self, config: Dict[str, Any]) -> None:
        self.config = config

    @abstractmethod
    def extract(self) -> List[Dict[str, Any]]:
        """Extract data from the source and return as a list of dictionaries."""
        pass


class DatabaseExtractor(BaseExtractor):
    """Extracts records from a SQL Database."""
    
    def __init__(self, config: Dict[str, Any], connection: Any) -> None:
        super().__init__(config)
        self.connection = connection

    def extract(self) -> List[Dict[str, Any]]:
        query = self.config.get("query")
        if not query:
            raise ValueError("Query not provided in database extractor config")
        
        logger.info(f"Executing extraction query: {query}")
        # TODO: Replace with actual database fetch execution
        return [{"id": 1, "source": "db", "status": "extracted"}]


class APIExtractor(BaseExtractor):
    """Extracts records from a REST API."""

    def __init__(self, config: Dict[str, Any], api_client: Any) -> None:
        super().__init__(config)
        self.api_client = api_client

    def extract(self) -> List[Dict[str, Any]]:
        endpoint = self.config.get("endpoint", "/")
        params = self.config.get("params", {})
        logger.info(f"Extracting data from API endpoint: {endpoint}")
        # TODO: Replace with actual API GET request execution
        return [{"id": 2, "source": "api", "status": "extracted"}]


class S3Extractor(BaseExtractor):
    """Extracts records from files stored in S3."""

    def __init__(self, config: Dict[str, Any], s3_client: Any) -> None:
        super().__init__(config)
        self.s3_client = s3_client

    def extract(self) -> List[Dict[str, Any]]:
        bucket = self.config.get("bucket")
        prefix = self.config.get("prefix", "")
        logger.info(f"Scanning S3 bucket '{bucket}' with prefix '{prefix}'")
        # TODO: Replace with actual S3 object retrieval and parsing
        return [{"id": 3, "source": "s3", "status": "extracted"}]
