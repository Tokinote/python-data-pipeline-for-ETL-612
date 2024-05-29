import csv
import json
import logging
from typing import List, Dict, Any
from pathlib import Path
from .exceptions import ExtractionError

logger = logging.getLogger(__name__)


class BaseExtractor:
    """Base class for all data extractors."""
    
    def extract(self) -> List[Dict[str, Any]]:
        """Extract data from the source."""
        raise NotImplementedError("Extract method must be implemented by subclasses.")


class CSVExtractor(BaseExtractor):
    """Extracts data from a CSV file."""
    
    def __init__(self, file_path: str, delimiter: str = ','):
        self.file_path = Path(file_path)
        self.delimiter = delimiter

    def extract(self) -> List[Dict[str, Any]]:
        if not self.file_path.exists():
            raise ExtractionError(f"CSV file not found: {self.file_path}")
        
        logger.info(f"Extracting data from CSV: {self.file_path}")
        data = []
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row in reader:
                    data.append(dict(row))
            logger.info(f"Successfully extracted {len(data)} rows from {self.file_path}")
            return data
        except Exception as e:
            logger.error(f"Failed to extract CSV: {e}")
            raise ExtractionError(f"CSV extraction failed: {e}") from e


class JSONExtractor(BaseExtractor):
    """Extracts data from a JSON file."""
    
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def extract(self) -> List[Dict[str, Any]]:
        if not self.file_path.exists():
            raise ExtractionError(f"JSON file not found: {self.file_path}")
            
        logger.info(f"Extracting data from JSON: {self.file_path}")
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, dict):
                    data = [data]
                logger.info(f"Successfully extracted {len(data)} records from {self.file_path}")
                return data
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON format in {self.file_path}: {e}")
            raise ExtractionError(f"JSON extraction failed: {e}") from e
