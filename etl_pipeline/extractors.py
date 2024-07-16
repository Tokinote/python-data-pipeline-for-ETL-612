import csv
import json
from pathlib import Path
from typing import Any, Dict, Generator, Union

from etl_pipeline.exceptions import ExtractionError, FileNotReadableError
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)

class BaseExtractor:
    """Base class for all data extractors."""
    def extract(self) -> Generator[Dict[str, Any], None, None]:
        raise NotImplementedError("Subclasses must implement the extract method.")

class CSVExtractor(BaseExtractor):
    """Extracts data from a CSV file."""
    def __init__(self, file_path: Union[str, Path], delimiter: str = ','):
        self.file_path = Path(file_path)
        self.delimiter = delimiter

    def extract(self) -> Generator[Dict[str, Any], None, None]:
        logger.info(f"Starting extraction from CSV: {self.file_path}")
        if not self.file_path.exists():
            raise FileNotReadableError(f"File not found: {self.file_path}")

        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row in reader:
                    yield row
        except Exception as e:
            logger.error(f"Failed to read CSV {self.file_path}: {e}")
            raise ExtractionError(f"Error extracting from CSV: {e}") from e

class JSONExtractor(BaseExtractor):
    """Extracts data from a JSON file."""
    def __init__(self, file_path: Union[str, Path]):
        self.file_path = Path(file_path)

    def extract(self) -> Generator[Dict[str, Any], None, None]:
        logger.info(f"Starting extraction from JSON: {self.file_path}")
        if not self.file_path.exists():
            raise FileNotReadableError(f"File not found: {self.file_path}")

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
        except Exception as e:
            logger.error(f"Failed to read JSON {self.file_path}: {e}")
            raise ExtractionError(f"Error extracting from JSON: {e}") from e
