class ETLError(Exception):
    """Base class for all ETL exceptions."""
    pass

class ConfigurationError(ETLError):
    """Raised when there is a configuration issue."""
    pass

class ConnectionError(ETLError):
    """Raised when a connection to a source or destination fails."""
    pass

class ExtractionError(ETLError):
    """Raised when data extraction fails."""
    pass

class TransformationError(ETLError):
    """Raised when data transformation fails."""
    pass

class LoadError(ETLError):
    """Raised when loading data fails."""
    pass

class ValidationError(ETLError):
    """Raised when data validation fails."""
    pass

class RateLimitExceededError(ConnectionError):
    """Raised when an API rate limit is exceeded and max retries are hit."""
    pass

class APITimeoutError(ConnectionError):
    """Raised when an external API service times out."""
    pass
