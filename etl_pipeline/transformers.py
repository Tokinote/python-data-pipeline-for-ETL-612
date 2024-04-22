import logging
from abc import ABC, abstractmethod
from typing import Any, Dict, List

logger = logging.getLogger(__name__)

class BaseTransformer(ABC):
    """Abstract base class for all data transformers."""

    @abstractmethod
    def transform(self, data: Any) -> Any:
        """Transform the input data."""
        pass

class DictTransformer(BaseTransformer):
    """A basic transformer for dictionary data, primarily for renaming keys."""

    def __init__(self, mapping: Dict[str, str] = None):
        self.mapping = mapping or {}

    def transform(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        logger.info(f"Transforming {len(data)} records.")
        transformed_data = []
        for record in data:
            new_record = {}
            for key, value in record.items():
                new_key = self.mapping.get(key, key)
                new_record[new_key] = value
            transformed_data.append(new_record)
        return transformed_data
