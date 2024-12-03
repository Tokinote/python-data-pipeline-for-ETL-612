import abc
from typing import Any, Dict, Iterator

from etl_pipeline.utils.logger import get_logger
from etl_pipeline.exceptions import ExtractionError

logger = get_logger(__name__)


class BaseExtractor(abc.ABC):
    """Abstract base class for all data extractors."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self._setup()

    def _setup(self) -> None:
        """Optional setup method for extractors."""
        pass

    @abc.abstractmethod
    def extract(self) -> Iterator[Dict[str, Any]]:
        """Extract data and yield records."""
        pass


class DatabaseExtractor(BaseExtractor):
    """Extractor for relational databases."""
    
    def __init__(self, config: Dict[str, Any], connection: Any):
        super().__init__(config)
        self.connection = connection

    def extract(self) -> Iterator[Dict[str, Any]]:
        query = self.config.get("query")
        if not query:
            raise ExtractionError("No query provided for DatabaseExtractor")
        
        logger.info(f"Executing extraction query: {query}")
        try:
            # Assumes the connection object provides an execute_yield method
            yield from self.connection.execute_yield(query)
        except Exception as e:
            logger.error(f"Failed to extract from database: {e}")
            raise ExtractionError(f"Database extraction failed: {e}") from e


class APIExtractor(BaseExtractor):
    """Extractor for REST APIs."""
    
    def __init__(self, config: Dict[str, Any], connection: Any):
        super().__init__(config)
        self.connection = connection

    def extract(self) -> Iterator[Dict[str, Any]]:
        endpoint = self.config.get("endpoint")
        if not endpoint:
            raise ExtractionError("No endpoint provided for APIExtractor")
        
        logger.info(f"Fetching data from API endpoint: {endpoint}")
        try:
            response = self.connection.get(endpoint)
            data = response.get("data", [])
            for record in data:
                yield record
        except Exception as e:
            logger.error(f"Failed to extract from API: {e}")
            raise ExtractionError(f"API extraction failed: {e}") from e
