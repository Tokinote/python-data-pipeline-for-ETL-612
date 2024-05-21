import csv
import json
from abc import ABC, abstractmethod
from typing import Any, Dict, Iterator
from pathlib import Path

from etl_pipeline.exceptions import DataExtractionError
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)

class BaseExtractor(ABC):
    """Base class for all data extractors."""
    
    def __init__(self, source: str):
        self.source = source
        
    @abstractmethod
    def extract(self) -> Iterator[Dict[str, Any]]:
        """Extract data from the source and yield records."""
        pass

class CSVExtractor(BaseExtractor):
    """Extracts records from a CSV file."""
    
    def __init__(self, source: str, delimiter: str = ','):
        super().__init__(source)
        self.delimiter = delimiter
        
    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info(f"Starting CSV extraction from {self.source}")
        try:
            with open(self.source, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row in reader:
                    yield row
            logger.info(f"CSV extraction completed for {self.source}")
        except FileNotFoundError as e:
            logger.error(f"File not found: {self.source}")
            raise DataExtractionError(f"Source file missing: {self.source}") from e
        except Exception as e:
            logger.error(f"Failed to extract from CSV: {self.source}")
            raise DataExtractionError(f"Error reading CSV {self.source}: {str(e)}") from e

class JSONExtractor(BaseExtractor):
    """Extracts records from a JSON file (expects a list of dicts)."""
    
    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info(f"Starting JSON extraction from {self.source}")
        try:
            with open(self.source, mode='r', encoding='utf-8') as f:
                data = json.load(f)
                if not isinstance(data, list):
                    raise DataExtractionError("JSON source must contain a list of records.")
                for row in data:
                    yield row
            logger.info(f"JSON extraction completed for {self.source}")
        except FileNotFoundError as e:
            logger.error(f"File not found: {self.source}")
            raise DataExtractionError(f"Source file missing: {self.source}") from e
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON in file: {self.source}")
            raise DataExtractionError(f"Failed to parse JSON {self.source}: {str(e)}") from e
        except Exception as e:
            logger.error(f"Failed to extract from JSON: {self.source}")
            raise DataExtractionError(f"Error reading JSON {self.source}: {str(e)}") from e
