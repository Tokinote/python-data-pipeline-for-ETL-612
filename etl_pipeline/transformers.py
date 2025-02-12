import abc
from typing import Any, Dict, List
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)

class BaseTransformer(abc.ABC):
    """Abstract base class for all data transformers."""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.logger = get_logger(self.__class__.__name__)

    @abc.abstractmethod
    def transform(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Transform the extracted data."""
        pass

class SchemaTransformer(BaseTransformer):
    """Transforms data to match a specific target schema."""
    
    def transform(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        schema_mapping = self.config.get("schema_mapping", {})
        if not schema_mapping:
            self.logger.warning("No schema mapping provided, passing data unchanged.")
            return data
        
        self.logger.info("Applying schema mapping transformations.")
        transformed = []
        for record in data:
            new_record = {}
            for source_key, target_key in schema_mapping.items():
                if source_key in record:
                    new_record[target_key] = record[source_key]
            
            if self.config.get("keep_unmapped", False):
                for k, v in record.items():
                    if k not in schema_mapping:
                        new_record[k] = v
                        
            transformed.append(new_record)
        return transformed

class DataCleansingTransformer(BaseTransformer):
    """Cleanses data by removing nulls or standardizing formats."""
    
    def transform(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        self.logger.info("Applying data cleansing operations.")
        cleaned = []
        mandatory_fields = self.config.get("mandatory_fields", [])
        
        for record in data:
            if any(record.get(f) is None for f in mandatory_fields):
                self.logger.debug(f"Dropping record missing mandatory fields: {record}")
                continue
                
            # Example basic string trimming applied globally
            if self.config.get("trim_strings", True):
                for k, v in record.items():
                    if isinstance(v, str):
                        record[k] = v.strip()
                        
            cleaned.append(record)
            
        return cleaned
