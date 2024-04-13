import csv
from pathlib import Path
from typing import Dict, Any, Generator
from .exceptions import DataExtractionError


class CSVExtractor:
    """Extracts data from CSV files."""

    def __init__(self, file_path: str, delimiter: str = ","):
        self.file_path = Path(file_path)
        self.delimiter = delimiter

    def extract(self) -> Generator[Dict[str, Any], None, None]:
        """Extract data from the CSV file row by row."""
        if not self.file_path.exists():
            raise DataExtractionError(f"File not found: {self.file_path}")

        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row in reader:
                    yield row
        except Exception as e:
            raise DataExtractionError(f"Failed to read CSV {self.file_path}: {str(e)}")
