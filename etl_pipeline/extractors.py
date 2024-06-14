import csv
from pathlib import Path
from typing import List, Dict, Any, Optional

from etl_pipeline.exceptions import ExtractionError
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)

class BaseExtractor:
    """Base class for all data extractors."""
    
    def extract(self) -> Any:
        """Extract data from the source."""
        raise NotImplementedError("Extract method must be implemented by subclasses.")


class CSVExtractor(BaseExtractor):
    """Extractor for reading data from CSV files."""
    
    def __init__(self, file_path: str, delimiter: str = ','):
        self.file_path = Path(file_path)
        self.delimiter = delimiter

    def extract(self) -> List[Dict[str, Any]]:
        """
        Extracts data from the CSV file into a list of dictionaries.
        
        Returns:
            List[Dict[str, Any]]: List of rows represented as dictionaries.
            
        Raises:
            ExtractionError: If file is not found or cannot be read.
        """
        logger.info(f"Starting extraction from {self.file_path}")
        
        if not self.file_path.exists():
            msg = f"Source file not found: {self.file_path}"
            logger.error(msg)
            raise ExtractionError(msg)

        data = []
        try:
            with self.file_path.open(mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row in reader:
                    data.append(row)
                    
            logger.info(f"Successfully extracted {len(data)} rows from {self.file_path}")
            return data
            
        except Exception as e:
            msg = f"Failed to extract data from CSV: {str(e)}"
            logger.error(msg)
            raise ExtractionError(msg) from e
