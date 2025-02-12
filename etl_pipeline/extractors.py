import abc
from typing import Any, Dict, List, Optional
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)

class BaseExtractor(abc.ABC):
    """Abstract base class for all data extractors."""
    
    def __init__(self, connection_manager: Any, config: Dict[str, Any]):
        self.connection_manager = connection_manager
        self.config = config
        self.logger = get_logger(self.__class__.__name__)

    @abc.abstractmethod
    def extract(self) -> List[Dict[str, Any]]:
        """Extract data from the source system."""
        pass

class DatabaseExtractor(BaseExtractor):
    """Extracts data from SQL databases."""
    
    def extract(self) -> List[Dict[str, Any]]:
        query = self.config.get("query")
        if not query:
            raise ValueError("Database extraction requires a 'query' in config.")
        
        self.logger.info(f"Executing extraction query: {query}")
        with self.connection_manager.get_connection() as conn:
            return conn.execute_query(query)

class APIExtractor(BaseExtractor):
    """Extracts data from REST APIs."""
    
    def extract(self) -> List[Dict[str, Any]]:
        endpoint = self.config.get("endpoint")
        params = self.config.get("params", {})
        
        if not endpoint:
            raise ValueError("API extraction requires an 'endpoint' in config.")
            
        self.logger.info(f"Extracting data from API endpoint: {endpoint}")
        client = self.connection_manager.get_client()
        response = client.get(endpoint, params=params)
        response.raise_for_status()
        
        data = response.json()
        if isinstance(data, dict) and self.config.get("data_key"):
            return data.get(self.config["data_key"], [])
        return data
