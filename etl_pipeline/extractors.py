import logging
from typing import List, Dict, Any
from etl_pipeline.connections.database import DatabaseManager

logger = logging.getLogger(__name__)

class BaseExtractor:
    """Base class for all data extractors."""
    def extract(self) -> List[Dict[str, Any]]:
        raise NotImplementedError("Extract method must be implemented by subclasses.")

class DatabaseExtractor(BaseExtractor):
    """
    Extracts records from a database source.
    Refactored to utilize the DatabaseManager context manager for safer execution.
    """
    def __init__(self, db_manager: DatabaseManager, query: str):
        self.db_manager = db_manager
        self.query = query

    def extract(self) -> List[Dict[str, Any]]:
        logger.info("Starting database extraction process.")
        results: List[Dict[str, Any]] = []
        
        # Refactored to use the new context manager
        with self.db_manager.get_connection() as conn:
            logger.debug(f"Executing query: {self.query}")
            # Mock extraction logic simulating cursor.fetchall()
            if conn.get("engine"): 
                results = [
                    {"id": 1, "status": "active", "value": 100},
                    {"id": 2, "status": "pending", "value": 150},
                    {"id": 3, "status": "active", "value": 200}
                ]
            else:
                logger.warning("Connection engine not found, returning empty results.")
                
        logger.info(f"Successfully extracted {len(results)} records.")
        return results
