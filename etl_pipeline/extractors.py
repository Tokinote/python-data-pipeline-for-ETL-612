import csv
import json
import logging
from typing import List, Dict, Any, Union
from pathlib import Path
from etl_pipeline.exceptions import DataExtractionError

logger = logging.getLogger(__name__)

class BaseExtractor:
    """Base class for all data extractors."""
    def extract(self) -> List[Dict[str, Any]]:
        raise NotImplementedError("Extractors must implement the extract method.")

class CSVExtractor(BaseExtractor):
    """Extracts data from a CSV file into a list of dictionaries."""
    def __init__(self, file_path: Union[str, Path]):
        self.file_path = Path(file_path)

    def extract(self) -> List[Dict[str, Any]]:
        logger.info(f"Starting CSV extraction from {self.file_path}")
        if not self.file_path.exists():
            raise DataExtractionError(f"CSV file not found: {self.file_path}")
        
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                data = [row for row in reader]
            logger.info(f"Successfully extracted {len(data)} rows from {self.file_path}")
            return data
        except Exception as e:
            logger.error(f"Error extracting CSV from {self.file_path}: {e}")
            raise DataExtractionError(f"Failed to extract CSV: {e}")

class JSONExtractor(BaseExtractor):
    """Extracts data from a JSON file into a list of dictionaries."""
    def __init__(self, file_path: Union[str, Path]):
        self.file_path = Path(file_path)

    def extract(self) -> List[Dict[str, Any]]:
        logger.info(f"Starting JSON extraction from {self.file_path}")
        if not self.file_path.exists():
            raise DataExtractionError(f"JSON file not found: {self.file_path}")
        
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, dict):
                    data = [data]
            logger.info(f"Successfully extracted {len(data)} records from {self.file_path}")
            return data
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON in {self.file_path}: {e}")
            raise DataExtractionError(f"Failed to decode JSON: {e}")
        except Exception as e:
            logger.error(f"Error extracting JSON from {self.file_path}: {e}")
            raise DataExtractionError(f"Failed to extract JSON: {e}")
