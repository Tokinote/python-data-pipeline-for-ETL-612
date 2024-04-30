class ETLBaseException(Exception):
    """Base exception for all ETL pipeline errors."""
    pass

class ConfigurationError(ETLBaseException):
    """Raised when there is a configuration issue."""
    pass

class DataExtractionError(ETLBaseException):
    """Raised when data extraction fails."""
    pass

class DataTransformationError(ETLBaseException):
    """Raised when data transformation fails."""
    pass

class DataLoaderError(ETLBaseException):
    """Raised when data loading fails."""
    pass
