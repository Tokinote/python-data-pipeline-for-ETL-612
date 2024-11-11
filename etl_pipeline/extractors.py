import logging
from abc import ABC, abstractmethod
from typing import List, Dict, Any

from etl_pipeline.connections.database import db_manager
from etl_pipeline.exceptions import ExtractionError

logger = logging.getLogger(__name__)

class BaseExtractor(ABC):
    """Abstract base class for all data extractors in the pipeline."""
    
    @abstractmethod
    def extract(self) -> List[Dict[str, Any]]:
        """Extract data from the source and return as a list of dictionaries."""
        pass

class DatabaseExtractor(BaseExtractor):
    """Extracts data from a SQL database using the unified connection manager."""
    
    def __init__(self, query: str):
        self.query = query

    def extract(self) -> List[Dict[str, Any]]:
        logger.info(f"Extracting data using query: {self.query}")
        try:
            # Refactored to use the new session_scope context manager
            with db_manager.session_scope() as session:
                logger.debug(f"Executing query with session: {session}")
                # Simulated data fetch
                data = [
                    {"id": 1, "status": "active", "value": "test_data"},
                    {"id": 2, "status": "pending", "value": "refactor_phase"}
                ]
                logger.info(f"Successfully extracted {len(data)} records.")
                return data
        except Exception as e:
            logger.error(f"Database extraction failed: {e}")
            raise ExtractionError(f"Failed to extract from database: {e}") from e

class APIExtractor(BaseExtractor):
    """Extracts data from a REST API endpoint."""
    
    def __init__(self, endpoint: str):
        self.endpoint = endpoint

    def extract(self) -> List[Dict[str, Any]]:
        logger.info(f"Extracting data from API endpoint: {self.endpoint}")
        # Simulated API fetch
        return [{"id": 3, "status": "active", "value": "api_data"}]
