import csv
import json
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Iterator, Dict, Any, Union

from etl_pipeline.exceptions import ExtractionError
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)


class BaseExtractor(ABC):
    """Base class for all data extractors."""
    
    @abstractmethod
    def extract(self) -> Iterator[Dict[str, Any]]:
        """Extract data and yield records one by one."""
        pass


class CSVExtractor(BaseExtractor):
    """Extracts records from a CSV file."""
    
    def __init__(self, file_path: Union[str, Path], delimiter: str = ','):
        self.file_path = Path(file_path)
        self.delimiter = delimiter
        
    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info(f"Starting extraction from CSV: {self.file_path}")
        if not self.file_path.exists():
            raise ExtractionError(f"File not found: {self.file_path}")
            
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row_num, row in enumerate(reader, start=1):
                    yield row
            logger.info(f"Successfully finished extracting {row_num} rows from CSV.")
        except Exception as e:
            logger.error(f"Failed to extract from CSV: {str(e)}")
            raise ExtractionError(f"CSV Extraction failed: {str(e)}") from e


class JSONExtractor(BaseExtractor):
    """Extracts records from a JSON file (expects a list of dicts)."""
    
    def __init__(self, file_path: Union[str, Path]):
        self.file_path = Path(file_path)
        
    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info(f"Starting extraction from JSON: {self.file_path}")
        if not self.file_path.exists():
            raise ExtractionError(f"File not found: {self.file_path}")
            
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                data = json.load(f)
                if not isinstance(data, list):
                    raise ExtractionError("JSON data must be a list of objects.")
                for item in data:
                    yield item
            logger.info(f"Successfully finished extracting {len(data)} items from JSON.")
        except Exception as e:
            logger.error(f"Failed to extract from JSON: {str(e)}")
            raise ExtractionError(f"JSON Extraction failed: {str(e)}") from e
