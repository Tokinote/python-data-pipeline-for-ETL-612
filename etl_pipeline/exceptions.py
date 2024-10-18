class ETLBaseException(Exception):
    """Base exception for the ETL pipeline."""
    pass

class ConfigurationError(ETLBaseException):
    """Raised when there is a configuration issue."""
    pass

class ConnectionError(ETLBaseException):
    """Raised when a connection to a source/target fails."""
    pass

class ExtractionError(ETLBaseException):
    """Raised when data extraction fails."""
    pass

class DataSourceNotFoundError(ExtractionError):
    """Raised when the specified data source cannot be found."""
    pass

class TransformationError(ETLBaseException):
    """Raised when data transformation fails."""
    pass

class LoadError(ETLBaseException):
    """Raised when data loading fails."""
    pass
