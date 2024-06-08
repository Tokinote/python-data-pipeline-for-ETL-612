import csv
import json
from typing import Iterator, Dict, Any
from pathlib import Path

from etl_pipeline.exceptions import ExtractionError
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)


class BaseExtractor:
    """Base class for all data extractors."""
    def extract(self) -> Iterator[Dict[str, Any]]:
        raise NotImplementedError("Subclasses must implement the extract method.")


class CSVExtractor(BaseExtractor):
    """Extracts data from a CSV file."""
    def __init__(self, file_path: str, delimiter: str = ','):
        self.file_path = Path(file_path)
        self.delimiter = delimiter

    def extract(self) -> Iterator[Dict[str, Any]]:
        if not self.file_path.exists():
            logger.error(f"CSV file not found: {self.file_path}")
            raise ExtractionError(f"File not found: {self.file_path}")

        logger.info(f"Extracting data from CSV: {self.file_path}")
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row in reader:
                    yield row
        except Exception as e:
            logger.error(f"Failed to extract from CSV: {str(e)}")
            raise ExtractionError(f"CSV Extraction failed: {str(e)}") from e


class JSONExtractor(BaseExtractor):
    """Extracts data from a JSON file."""
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def extract(self) -> Iterator[Dict[str, Any]]:
        if not self.file_path.exists():
            logger.error(f"JSON file not found: {self.file_path}")
            raise ExtractionError(f"File not found: {self.file_path}")

        logger.info(f"Extracting data from JSON: {self.file_path}")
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
            logger.error(f"Invalid JSON format in {self.file_path}: {str(e)}")
            raise ExtractionError(f"JSON Decoding failed: {str(e)}") from e
        except Exception as e:
            logger.error(f"Failed to extract from JSON: {str(e)}")
            raise ExtractionError(f"JSON Extraction failed: {str(e)}") from e
