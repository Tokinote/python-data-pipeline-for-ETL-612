import abc
import csv
from typing import Any, Dict, Iterable, List, Optional

from etl_pipeline.utils.logger import get_logger
from etl_pipeline.connections.database import DatabaseConnection

logger = get_logger(__name__)


class BaseLoader(abc.ABC):
    """Abstract base class for all data loaders."""
    
    @abc.abstractmethod
    def load(self, data: Iterable[Dict[str, Any]]) -> None:
        """Load records into the target destination."""
        pass


class CSVLoader(BaseLoader):
    """Loads data into a CSV file."""
    
    def __init__(self, file_path: str, fieldnames: List[str], delimiter: str = ','):
        self.file_path = file_path
        self.fieldnames = fieldnames
        self.delimiter = delimiter

    def load(self, data: Iterable[Dict[str, Any]]) -> None:
        logger.info(f"Starting load process to CSV: {self.file_path}")
        try:
            with open(self.file_path, mode='w', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=self.fieldnames, delimiter=self.delimiter)
                writer.writeheader()
                
                count = 0
                for row in data:
                    writer.writerow(row)
                    count += 1
                    
            logger.info(f"Successfully loaded {count} records to CSV.")
        except Exception as e:
            logger.error(f"Failed to load data to CSV '{self.file_path}': {e}")
            raise


class DatabaseLoader(BaseLoader):
    """Loads data into a database table using bulk insert."""
    
    def __init__(self, table_name: str, connection: DatabaseConnection, batch_size: int = 1000):
        self.table_name = table_name
        self.connection = connection
        self.batch_size = batch_size

    def load(self, data: Iterable[Dict[str, Any]]) -> None:
        logger.info(f"Starting load process to database table: {self.table_name}")
        
        batch = []
        total_loaded = 0
        
        try:
            for record in data:
                batch.append(record)
                if len(batch) >= self.batch_size:
                    self.connection.bulk_insert(self.table_name, batch)
                    total_loaded += len(batch)
                    batch.clear()
                    
            if batch:
                self.connection.bulk_insert(self.table_name, batch)
                total_loaded += len(batch)
                
            logger.info(f"Successfully loaded {total_loaded} records to table '{self.table_name}'.")
        except Exception as e:
            logger.error(f"Failed to load data to database table '{self.table_name}': {e}")
            raise
