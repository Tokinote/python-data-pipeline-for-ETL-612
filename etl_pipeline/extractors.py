import abc
import pandas as pd
from typing import Any, Dict, List, Optional
from etl_pipeline.utils.logger import get_logger
from etl_pipeline.connections.database import DatabaseConnection
from etl_pipeline.connections.s3 import S3Connection

logger = get_logger(__name__)

class BaseExtractor(abc.ABC):
    """Base class for all data extractors."""
    @abc.abstractmethod
    def extract(self) -> Any:
        pass

class DatabaseExtractor(BaseExtractor):
    """Extracts data from a relational database using a SQL query."""
    def __init__(self, connection: DatabaseConnection, query: str):
        self.connection = connection
        self.query = query

    def extract(self) -> pd.DataFrame:
        logger.info(f"Extracting data from database using query: {self.query}")
        return self.connection.execute_query(self.query)

class S3Extractor(BaseExtractor):
    """Extracts data files (CSV/JSON) from an S3 bucket into a pandas DataFrame."""
    def __init__(self, connection: S3Connection, bucket_name: str, file_key: str, file_format: str = 'csv'):
        self.connection = connection
        self.bucket_name = bucket_name
        self.file_key = file_key
        self.file_format = file_format.lower()

    def extract(self) -> pd.DataFrame:
        logger.info(f"Extracting {self.file_format} file '{self.file_key}' from S3 bucket '{self.bucket_name}'")
        
        obj = self.connection.get_object(self.bucket_name, self.file_key)
        body = obj['Body']
        
        if self.file_format == 'csv':
            df = pd.read_csv(body)
        elif self.file_format == 'json':
            df = pd.read_json(body)
        else:
            logger.error(f"Unsupported file format: {self.file_format}")
            raise ValueError(f"Unsupported file format: {self.file_format}")
            
        logger.info(f"Successfully extracted {len(df)} records from S3")
        return df
