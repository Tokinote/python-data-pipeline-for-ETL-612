import csv
import json
import logging
from typing import Any, Dict, Iterator

from etl_pipeline.exceptions import ExtractionError

logger = logging.getLogger(__name__)


class BaseExtractor:
    """Base class for all data extractors."""
    
    def extract(self) -> Iterator[Dict[str, Any]]:
        """Yields records as dictionaries."""
        raise NotImplementedError("Subclasses must implement the extract method.")


class CSVExtractor(BaseExtractor):
    """Extracts records from a CSV file."""
    
    def __init__(self, file_path: str, delimiter: str = ',') -> None:
        self.file_path = file_path
        self.delimiter = delimiter

    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info(f"Extracting data from CSV: {self.file_path}")
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row in reader:
                    yield row
        except FileNotFoundError as e:
            logger.error(f"CSV file not found: {self.file_path}")
            raise ExtractionError(f"Failed to find CSV file: {e}") from e
        except Exception as e:
            logger.error(f"Error reading CSV file {self.file_path}: {e}")
            raise ExtractionError(f"Error reading CSV: {e}") from e


class JSONExtractor(BaseExtractor):
    """Extracts records from a JSON file containing an array of objects."""
    
    def __init__(self, file_path: str) -> None:
        self.file_path = file_path

    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info(f"Extracting data from JSON: {self.file_path}")
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                data = json.load(f)
                if not isinstance(data, list):
                    raise ExtractionError("JSON data must be an array of objects.")
                for item in data:
                    yield item
        except FileNotFoundError as e:
            logger.error(f"JSON file not found: {self.file_path}")
            raise ExtractionError(f"Failed to find JSON file: {e}") from e
        except Exception as e:
            logger.error(f"Error reading JSON file {self.file_path}: {e}")
            raise ExtractionError(f"Error reading JSON: {e}") from e
