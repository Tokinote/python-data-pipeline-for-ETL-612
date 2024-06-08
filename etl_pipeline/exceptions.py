class ETLError(Exception):
    """Base exception for all ETL pipeline errors."""
    pass


class ConfigurationError(ETLError):
    """Raised when there is a configuration issue."""
    pass


class ValidationError(ETLError):
    """Raised when data validation fails."""
    pass


class ExtractionError(ETLError):
    """Raised when data extraction fails."""
    pass


class TransformationError(ETLError):
    """Raised when data transformation fails."""
    pass


class LoadError(ETLError):
    """Raised when data loading fails."""
    pass
