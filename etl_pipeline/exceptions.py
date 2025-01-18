class ETLError(Exception):
    """Base class for all ETL pipeline exceptions."""
    pass

class ConfigurationError(ETLError):
    """Raised when there is a configuration error."""
    pass

class ConnectionFailedError(ETLError):
    """Raised when a connection to a database or API fails."""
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

class ValidationError(ETLError):
    """Raised when data validation fails."""
    pass

class S3OperationError(ConnectionFailedError):
    """Raised when an AWS S3 operation fails."""
    pass
