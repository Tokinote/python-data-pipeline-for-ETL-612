import logging
from typing import Dict, Any, Optional, List

logger = logging.getLogger(__name__)

def validate_record(record: Optional[Dict[str, Any]], required_fields: Optional[List[str]] = None) -> bool:
    """
    Validates that a single data record contains all required fields and is not null.
    """
    if record is None:
        logger.warning("Validation failed: record is None.")
        return False
        
    if not isinstance(record, dict):
        logger.warning(f"Validation failed: expected dict, got {type(record).__name__}.")
        return False

    if required_fields is None:
        required_fields = []

    for field in required_fields:
        if field not in record:
            logger.warning(f"Validation failed: missing required field '{field}'.")
            return False
            
        if record[field] is None:
            logger.warning(f"Validation failed: required field '{field}' contains null value.")
            return False

    return True
