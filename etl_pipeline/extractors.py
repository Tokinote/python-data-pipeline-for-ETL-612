import abc
import csv
from typing import Any, Dict, Generator, Optional

from etl_pipeline.utils.logger import get_logger
from etl_pipeline.connections.database import DatabaseConnection

logger = get_logger(__name__)


class BaseExtractor(abc.ABC):
    """Abstract base class for all data extractors."""
    
    @abc.abstractmethod
    def extract(self) -> Generator[Dict[str, Any], None, None]:
        """Extract data and yield records as dictionaries."""
        pass


class CSVExtractor(BaseExtractor):
    """Extracts data from a CSV file."""
    
    def __init__(self, file_path: str, delimiter: str = ','):
        self.file_path = file_path
        self.delimiter = delimiter

    def extract(self) -> Generator[Dict[str, Any], None, None]:
        logger.info(f"Starting extraction from CSV: {self.file_path}")
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row_num, row in enumerate(reader, start=1):
                    yield row
            logger.info(f"Successfully extracted data from CSV: {self.file_path}")
        except Exception as e:
            logger.error(f"Failed to extract from CSV '{self.file_path}': {e}")
            raise


class DatabaseExtractor(BaseExtractor):
    """Extracts data using a SQL query from a database connection."""
    
    def __init__(self, query: str, connection: DatabaseConnection):
        self.query = query
        self.connection = connection

    def extract(self) -> Generator[Dict[str, Any], None, None]:
        logger.info("Starting database extraction query.")
        try:
            results = self.connection.execute_query(self.query)
            for row in results:
                yield dict(row)
            logger.info("Successfully completed database extraction.")
        except Exception as e:
            logger.error(f"Database extraction failed: {e}")
            raise
