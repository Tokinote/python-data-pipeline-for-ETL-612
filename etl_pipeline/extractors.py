import csv
import json
from typing import Dict, Any, Generator
from pathlib import Path

from etl_pipeline.exceptions import ExtractionError
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)


class BaseExtractor:
    """Base class for all data extractors."""
    
    def extract(self) -> Generator[Dict[str, Any], None, None]:
        """Extract data and yield records one by one."""
        raise NotImplementedError("Extract method must be implemented by subclasses.")


class CSVExtractor(BaseExtractor):
    """Extracts data from a CSV file."""
    
    def __init__(self, file_path: str, delimiter: str = ','):
        self.file_path = Path(file_path)
        self.delimiter = delimiter

    def extract(self) -> Generator[Dict[str, Any], None, None]:
        logger.info(f"Starting extraction from CSV: {self.file_path}")
        if not self.file_path.exists():
            raise ExtractionError(f"File not found: {self.file_path}")
        
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row in reader:
                    yield row
        except Exception as e:
            logger.error(f"Failed to extract from {self.file_path}: {str(e)}")
            raise ExtractionError(f"CSV extraction failed: {str(e)}") from e


class JSONExtractor(BaseExtractor):
    """Extracts data from a JSON file."""
    
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def extract(self) -> Generator[Dict[str, Any], None, None]:
        logger.info(f"Starting extraction from JSON: {self.file_path}")
        if not self.file_path.exists():
            raise ExtractionError(f"File not found: {self.file_path}")
        
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, list):
                    for item in data:
                        yield item
                elif isinstance(data, dict):
                    yield data
                else:
                    raise ExtractionError("JSON data must be a dictionary or a list of dictionaries.")
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON in {self.file_path}: {str(e)}")
            raise ExtractionError(f"JSON decode failed: {str(e)}") from e
        except Exception as e:
            logger.error(f"Failed to extract from {self.file_path}: {str(e)}")
            raise ExtractionError(f"JSON extraction failed: {str(e)}") from e
