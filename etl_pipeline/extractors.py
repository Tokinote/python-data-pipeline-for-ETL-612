import csv
import json
from abc import ABC, abstractmethod
from typing import Iterator, Dict, Any

from etl_pipeline.exceptions import ExtractorError
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)


class BaseExtractor(ABC):
    """Abstract base class for all data extractors."""
    
    @abstractmethod
    def extract(self) -> Iterator[Dict[str, Any]]:
        """Extracts data and yields it record by record."""
        pass


class CSVExtractor(BaseExtractor):
    """Extracts data from a CSV file."""
    
    def __init__(self, file_path: str, delimiter: str = ','):
        self.file_path = file_path
        self.delimiter = delimiter

    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info(f"Starting CSV extraction from {self.file_path}")
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row in reader:
                    yield row
        except FileNotFoundError as e:
            logger.error(f"File not found: {self.file_path}")
            raise ExtractorError(f"Failed to find file {self.file_path}") from e
        except Exception as e:
            logger.error(f"Error during CSV extraction: {str(e)}")
            raise ExtractorError(f"Error extracting from CSV: {str(e)}") from e


class JSONExtractor(BaseExtractor):
    """Extracts data from a JSON file (array of objects)."""
    
    def __init__(self, file_path: str):
        self.file_path = file_path

    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info(f"Starting JSON extraction from {self.file_path}")
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                data = json.load(f)
                if not isinstance(data, list):
                    raise ExtractorError("JSON root must be an array of objects")
                for item in data:
                    yield item
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON in {self.file_path}")
            raise ExtractorError(f"Failed to parse JSON: {str(e)}") from e
        except Exception as e:
            logger.error(f"Error during JSON extraction: {str(e)}")
            raise ExtractorError(f"Error extracting from JSON: {str(e)}") from e
