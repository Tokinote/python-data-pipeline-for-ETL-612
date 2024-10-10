import time
from typing import Dict, Any


class MetricsTracker:
    """Tracks execution metrics for the ETL pipeline."""

    def __init__(self) -> None:
        self.start_time: float = 0.0
        self.end_time: float = 0.0
        self.records_extracted: int = 0
        self.records_transformed: int = 0
        self.records_loaded: int = 0
        self.errors: int = 0
        self.custom_metrics: Dict[str, Any] = {}

    def start(self) -> None:
        """Start the pipeline timer."""
        self.start_time = time.time()

    def stop(self) -> None:
        """Stop the pipeline timer."""
        self.end_time = time.time()

    def increment_extracted(self, count: int = 1) -> None:
        """Increment extracted records count."""
        self.records_extracted += count

    def increment_transformed(self, count: int = 1) -> None:
        """Increment transformed records count."""
        self.records_transformed += count

    def increment_loaded(self, count: int = 1) -> None:
        """Increment loaded records count."""
        self.records_loaded += count

    def record_error(self) -> None:
        """Increment error count."""
        self.errors += 1

    def add_custom_metric(self, key: str, value: Any) -> None:
        """Add a custom metric."""
        self.custom_metrics[key] = value

    def get_summary(self) -> Dict[str, Any]:
        """Return a summary of all metrics."""
        if self.end_time:
            duration = self.end_time - self.start_time
        else:
            duration = time.time() - self.start_time
            
        return {
            "duration_seconds": round(duration, 4),
            "records_extracted": self.records_extracted,
            "records_transformed": self.records_transformed,
            "records_loaded": self.records_loaded,
            "errors": self.errors,
            "custom_metrics": self.custom_metrics
        }
