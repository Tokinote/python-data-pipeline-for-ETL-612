from dataclasses import dataclass, field
from typing import Any, Dict, Optional
from datetime import datetime
from .base import BaseModel


@dataclass
class EtlMetadata(BaseModel):
    """Metadata associated with an ETL record."""
    source: str
    extracted_at: datetime = field(default_factory=datetime.utcnow)
    version: str = "1.0"


@dataclass
class EtlRecord(BaseModel):
    """Standardized record format for data flowing through the pipeline."""
    record_id: str
    payload: Dict[str, Any]
    metadata: EtlMetadata
    is_valid: bool = True
    error_context: Optional[str] = None

    def mark_invalid(self, reason: str) -> None:
        """Flags the record as invalid and records the reason."""
        self.is_valid = False
        self.error_context = reason
