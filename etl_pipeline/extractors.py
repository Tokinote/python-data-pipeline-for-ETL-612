import json
import csv
from io import StringIO
from typing import List, Dict, Any
from etl_pipeline.utils.logger import get_logger
from etl_pipeline.exceptions import ExtractionError
from etl_pipeline.connections.s3 import S3Connection

logger = get_logger(__name__)

class BaseExtractor:
    """Base class for all data extractors."""
    def extract(self) -> List[Dict[str, Any]]:
        raise NotImplementedError("Subclasses must implement the extract method")

class S3Extractor(BaseExtractor):
    """Extracts structured data from files stored in an S3 bucket."""
    def __init__(self, s3_connection: S3Connection, prefix: str = "", file_type: str = "json"):
        self.s3 = s3_connection
        self.prefix = prefix
        self.file_type = file_type.lower()
        
    def extract(self) -> List[Dict[str, Any]]:
        logger.info(f"Starting extraction from S3 prefix: {self.prefix}")
        try:
            keys = self.s3.list_objects(prefix=self.prefix)
            data = []
            
            for key in keys:
                if not key.endswith(f".{self.file_type}"):
                    continue
                    
                logger.debug(f"Extracting data from S3 object: {key}")
                raw_data = self.s3.get_object(key)
                parsed = self._parse_data(raw_data.decode('utf-8'))
                data.extend(parsed)
                
            logger.info(f"Successfully extracted {len(data)} records from S3.")
            return data
        except Exception as e:
            logger.error(f"Extraction failed: {str(e)}")
            raise ExtractionError(f"Failed to extract data from S3: {e}")

    def _parse_data(self, content: str) -> List[Dict[str, Any]]:
        """Parses raw string content based on the configured file type."""
        if self.file_type == "json":
            # Assuming JSON Lines format for batch processing
            return [json.loads(line) for line in content.splitlines() if line.strip()]
        elif self.file_type == "csv":
            reader = csv.DictReader(StringIO(content))
            return list(reader)
        else:
            raise ExtractionError(f"Unsupported file type: {self.file_type}. Supported types are 'json' and 'csv'.")
