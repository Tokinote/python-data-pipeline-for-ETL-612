class ETLError(Exception):
    """Base exception for the ETL pipeline."""
    pass


class ConfigError(ETLError):
    """Raised when configuration is invalid or missing."""
    pass


class ExtractionError(ETLError):
    """Raised when data extraction fails."""
    pass


class TransformError(ETLError):
    """Raised when data transformation fails."""
    pass


class LoadError(ETLError):
    """Raised when data loading fails."""
    pass


class ValidationError(ETLError):
    """Raised when data validation fails."""
    pass
