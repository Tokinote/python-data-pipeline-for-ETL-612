import abc
import logging
from typing import Any, Dict, List, Optional

from etl_pipeline.connections.database import DatabaseConnection
from etl_pipeline.connections.api import APIClient
from etl_pipeline.exceptions import ExtractionError

logger = logging.getLogger(__name__)


class BaseExtractor(abc.ABC):
    """Abstract base class for all data extractors."""

    @abc.abstractmethod
    def extract(self, *args, **kwargs) -> List[Dict[str, Any]]:
        """Extract data from the source system."""
        pass


class DatabaseExtractor(BaseExtractor):
    """Extracts records from a database source."""

    def __init__(self, connection: DatabaseConnection):
        self.connection = connection

    def extract(self, query: str, params: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        logger.info(f"Extracting data from database using query: {query}")
        try:
            results = self.connection.execute(query, params)
            logger.debug(f"Extracted {len(results)} records from database.")
            return results
        except Exception as e:
            logger.error(f"Database extraction failed: {e}")
            raise ExtractionError(f"Failed to extract from DB: {e}") from e


class APIExtractor(BaseExtractor):
    """Extracts records from an API endpoint."""

    def __init__(self, client: APIClient):
        self.client = client

    def extract(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        logger.info(f"Extracting data from API endpoint: {endpoint}")
        try:
            response = self.client.get(endpoint, params=params)
            # Assuming the API returns a paginated list or a direct list under 'data' key
            results = response.get("data", [])
            logger.debug(f"Extracted {len(results)} records from API.")
            return results
        except Exception as e:
            logger.error(f"API extraction failed: {e}")
            raise ExtractionError(f"Failed to extract from API: {e}") from e
