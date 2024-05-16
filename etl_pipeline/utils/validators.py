from typing import Any, Dict, List
from ..exceptions import ETLError


class ValidationError(ETLError):
    """Raised when data validation fails."""
    pass


def validate_schema(data: List[Dict[str, Any]], required_keys: set) -> bool:
    """
    Validate that all dictionaries in the data list contain the required keys.
    
    Args:
        data: A list of dictionaries representing the records.
        required_keys: A set of keys that must be present in every record.
        
    Returns:
        True if validation passes.
        
    Raises:
        ValidationError: If any record is missing required keys.
    """
    if not isinstance(data, list):
        raise ValidationError("Data must be a list of dictionaries.")
        
    for index, record in enumerate(data):
        if not isinstance(record, dict):
            raise ValidationError(f"Record at index {index} is not a dictionary.")
            
        missing_keys = required_keys - set(record.keys())
        if missing_keys:
            raise ValidationError(
                f"Record at index {index} is missing required keys: {missing_keys}"
            )
            
    return True
