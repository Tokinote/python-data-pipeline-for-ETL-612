import csv
from typing import Iterator, Dict, Any
from etl_pipeline.utils.logger import get_logger
from etl_pipeline.connections.database import DatabaseConnection
from etl_pipeline.connections.s3 import S3Connection
from etl_pipeline.exceptions import ExtractionError

logger = get_logger(__name__)

class BaseExtractor:
    """Base class for all data extractors."""
    def extract(self) -> Iterator[Dict[str, Any]]:
        raise NotImplementedError("Extract method must be implemented by subclasses.")

class DatabaseExtractor(BaseExtractor):
    """Extracts records from a SQL database."""
    def __init__(self, db_connection: DatabaseConnection, query: str):
        self.db = db_connection
        self.query = query

    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info("Executing database extraction query.")
        try:
            results = self.db.execute_query(self.query)
            for row in results:
                yield dict(row)
        except Exception as e:
            logger.error(f"Database extraction failed: {e}")
            raise ExtractionError(f"Database extraction failed: {e}")

class S3CSVExtractor(BaseExtractor):
    """Extracts records from a CSV file hosted in AWS S3."""
    def __init__(self, s3_connection: S3Connection, file_key: str, delimiter: str = ','):
        self.s3_connection = s3_connection
        self.file_key = file_key
        self.delimiter = delimiter

    def extract(self) -> Iterator[Dict[str, Any]]:
        logger.info(f"Starting CSV extraction from S3: {self.file_key}")
        try:
            stream = self.s3_connection.get_object_stream(self.file_key)
            # Decode byte stream to string line-by-line to avoid loading entire file in memory
            lines = (line.decode('utf-8') for line in stream.iter_lines())
            reader = csv.DictReader(lines, delimiter=self.delimiter)
            
            for row_count, row in enumerate(reader, start=1):
                yield row
                if row_count % 5000 == 0:
                    logger.debug(f"Extracted {row_count} rows from S3 file {self.file_key}.")
                    
            logger.info(f"Completed extraction of {self.file_key}")
        except Exception as e:
            logger.error(f"S3 extraction failed for {self.file_key}: {e}")
            raise ExtractionError(f"S3 CSV extraction failed: {e}")
