from dataclasses import dataclass, asdict
from typing import Any, Dict


@dataclass
class BaseModel:
    """Base data model for ETL pipeline entities."""

    def to_dict(self) -> Dict[str, Any]:
        """Convert the model instance to a dictionary."""
        return asdict(self)
