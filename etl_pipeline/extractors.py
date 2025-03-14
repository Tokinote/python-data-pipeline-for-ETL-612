import logging
from typing import Dict, Any, List, Union
from etl_pipeline.exceptions import ExtractionError
from etl_pipeline.connections.api import APIConnection

logger = logging.getLogger(__name__)

class APIExtractor:
    def __init__(self, api_connection: APIConnection, endpoint: str):
        self.api_connection = api_connection
        self.endpoint = endpoint

    def extract(self, params: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Extracts data from the configured API endpoint."""
        logger.info(f"Starting extraction from {self.endpoint}")
        try:
            response = self.api_connection.get(self.endpoint, params=params)
            return self._parse_response(response)
        except Exception as e:
            logger.error(f"Extraction failed for {self.endpoint}: {e}")
            raise ExtractionError(f"Failed to extract data: {e}")

    def _parse_response(self, response: Union[Dict, List]) -> List[Dict[str, Any]]:
        """Parses the response to always return a list of records."""
        if isinstance(response, list):
            return response
        elif isinstance(response, dict):
            # Handle common paginated or wrapped dictionary responses
            for key in ['data', 'items', 'results']:
                if key in response and isinstance(response[key], list):
                    return response[key]
            
            logger.warning("Unrecognized dictionary structure in API response. Wrapping in list.")
            return [response]
        else:
            raise ExtractionError(f"Unexpected response type from API: {type(response)}")
