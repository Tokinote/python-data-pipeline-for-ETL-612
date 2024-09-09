import logging
from typing import Any, Dict, Iterator

logger = logging.getLogger(__name__)


class BaseTransformer:
    """Base class for data transformers."""
    
    def transform(self, data: Iterator[Dict[str, Any]]) -> Iterator[Dict[str, Any]]:
        """Applies transformation to a stream of records."""
        raise NotImplementedError("Subclasses must implement the transform method.")


class FieldRenamer(BaseTransformer):
    """Renames fields in the data stream based on a provided mapping."""
    
    def __init__(self, mapping: Dict[str, str]) -> None:
        self.mapping = mapping

    def transform(self, data: Iterator[Dict[str, Any]]) -> Iterator[Dict[str, Any]]:
        logger.info(f"Applying FieldRenamer with mapping: {self.mapping}")
        for record in data:
            new_record = record.copy()
            for old_key, new_key in self.mapping.items():
                if old_key in new_record:
                    new_record[new_key] = new_record.pop(old_key)
            yield new_record
