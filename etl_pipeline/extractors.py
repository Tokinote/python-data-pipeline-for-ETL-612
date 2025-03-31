import abc
import csv
import json
import logging
from typing import List, Dict, Any, Optional

from etl_pipeline.connections.database import DatabaseConnection
from etl_pipeline.connections.s3 import S3Connection
from etl_pipeline.connections.sftp import SFTPConnection
from etl_pipeline.exceptions import ExtractorError

logger = logging.getLogger(__name__)


class BaseExtractor(abc.ABC):
    """Abstract base class for all data extractors."""
    
    @abc.abstractmethod
    def extract(self) -> List[Dict[str, Any]]:
        """Extract data and return as a list of dictionaries."""
        pass


class DatabaseExtractor(BaseExtractor):
    """Extracts data from a SQL database."""
    
    def __init__(self, connection: DatabaseConnection, query: str):
        self.connection = connection
        self.query = query

    def extract(self) -> List[Dict[str, Any]]:
        logger.info(f"Extracting data using query: {self.query}")
        try:
            with self.connection.get_connection() as conn:
                with conn.cursor(dictionary=True) as cursor:
                    cursor.execute(self.query)
                    results = cursor.fetchall()
            logger.info(f"Extracted {len(results)} rows from database.")
            return results
        except Exception as e:
            logger.error(f"Failed to extract from database: {e}")
            raise ExtractorError(f"Database extraction failed: {e}") from e


class S3Extractor(BaseExtractor):
    """Extracts data from an S3 bucket."""
    
    def __init__(self, connection: S3Connection, bucket: str, key: str, file_format: str = 'csv'):
        self.connection = connection
        self.bucket = bucket
        self.key = key
        self.file_format = file_format.lower()

    def extract(self) -> List[Dict[str, Any]]:
        logger.info(f"Extracting {self.file_format} file from s3://{self.bucket}/{self.key}")
        try:
            content = self.connection.read_file(self.bucket, self.key)
            if self.file_format == 'csv':
                reader = csv.DictReader(content.splitlines())
                results = [row for row in reader]
            elif self.file_format == 'json':
                results = json.loads(content)
                if isinstance(results, dict):
                    results = [results]
            else:
                raise ExtractorError(f"Unsupported file format: {self.file_format}")
            
            logger.info(f"Extracted {len(results)} records from S3.")
            return results
        except Exception as e:
            logger.error(f"Failed to extract from S3: {e}")
            raise ExtractorError(f"S3 extraction failed: {e}") from e


class SFTPExtractor(BaseExtractor):
    """Extracts data from an SFTP server."""
    
    def __init__(self, connection: SFTPConnection, remote_path: str, file_format: str = 'csv'):
        self.connection = connection
        self.remote_path = remote_path
        self.file_format = file_format.lower()

    def extract(self) -> List[Dict[str, Any]]:
        logger.info(f"Extracting {self.file_format} file from SFTP path {self.remote_path}")
        try:
            content_bytes = self.connection.read_file(self.remote_path)
            content = content_bytes.decode('utf-8')
            if self.file_format == 'csv':
                reader = csv.DictReader(content.splitlines())
                results = [row for row in reader]
            elif self.file_format == 'json':
                results = json.loads(content)
                if isinstance(results, dict):
                    results = [results]
            else:
                raise ExtractorError(f"Unsupported file format: {self.file_format}")
            
            logger.info(f"Extracted {len(results)} records from SFTP.")
            return results
        except Exception as e:
            logger.error(f"Failed to extract from SFTP: {e}")
            raise ExtractorError(f"SFTP extraction failed: {e}") from e
