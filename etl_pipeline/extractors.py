import csv
import json
from abc import ABC, abstractmethod
from typing import Any, Dict, Iterator
from pathlib import Path

from etl_pipeline.exceptions import ExtractionError, DataSourceNotFoundError
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)

class BaseExtractor(ABC):
    """Base class for all data extractors in the pipeline."""

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def extract(self) -> Iterator[Dict[str, Any]]:
        """Extracts data and yields records as dictionaries."""
        pass

class CSVExtractor(BaseExtractor):
    """Extracts data from a CSV file source."""

    def __init__(self, name: str, file_path: str, delimiter: str = ','):
        super().__init__(name)
        self.file_path = Path(file_path)
        self.delimiter = delimiter

    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info(f"Starting extraction from CSV: {self.file_path}")
        if not self.file_path.exists():
            raise DataSourceNotFoundError(f"CSV file not found: {self.file_path}")

        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row_num, row in enumerate(reader, start=1):
                    yield dict(row)
        except Exception as e:
            logger.error(f"Failed to extract from CSV: {str(e)}")
            raise ExtractionError(f"Error reading CSV {self.file_path}: {str(e)}") from e

class JSONExtractor(BaseExtractor):
    """Extracts data from a JSON file (Array of objects)."""

    def __init__(self, name: str, file_path: str):
        super().__init__(name)
        self.file_path = Path(file_path)

    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info(f"Starting extraction from JSON: {self.file_path}")
        if not self.file_path.exists():
            raise DataSourceNotFoundError(f"JSON file not found: {self.file_path}")

        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                data = json.load(f)
                if not isinstance(data, list):
                    raise ExtractionError("JSON data must be an array of objects.")
                for item in data:
                    yield item
        except Exception as e:
            logger.error(f"Failed to extract from JSON: {str(e)}")
            raise ExtractionError(f"Error reading JSON {self.file_path}: {str(e)}") from e
