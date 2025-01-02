from abc import ABC, abstractmethod
from typing import Any, Dict, List
from .utils.logger import get_logger

logger = get_logger(__name__)

class BaseTransformer(ABC):
    """Abstract base class for all data transformers."""
    
    @abstractmethod
    def transform(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Transform the input data and return the processed records."""
        pass

class CleanseTransformer(BaseTransformer):
    """Transformer that removes null values and strips strings."""
    def transform(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        logger.info(f"Cleansing {len(data)} records...")
        cleaned_data = []
        for record in data:
            cleaned_record = {}
            for k, v in record.items():
                if v is not None:
                    cleaned_record[k] = v.strip() if isinstance(v, str) else v
            if cleaned_record:
                cleaned_data.append(cleaned_record)
        return cleaned_data

class TypeCastTransformer(BaseTransformer):
    """Transformer that casts fields to specific types based on a provided schema."""
    def __init__(self, schema: Dict[str, type]):
        self.schema = schema

    def transform(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        logger.info("Applying type casting based on schema...")
        casted_data = []
        for record in data:
            casted_record = dict(record)
            for field, field_type in self.schema.items():
                if field in casted_record and casted_record[field] is not None:
                    try:
                        casted_record[field] = field_type(casted_record[field])
                    except (ValueError, TypeError) as e:
                        logger.warning(f"Failed to cast {field} to {field_type}: {e}")
            casted_data.append(casted_record)
        return casted_data
