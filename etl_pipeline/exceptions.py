class ETLError(Exception):
    """Base exception for all ETL pipeline errors."""
    pass


class ConfigurationError(ETLError):
    """Raised when there is a configuration error."""
    pass


class ConnectionError(ETLError):
    """Raised when a connection to a source or destination fails."""
    pass


class ExtractorError(ETLError):
    """Raised when data extraction fails."""
    pass


class TransformerError(ETLError):
    """Raised when data transformation fails."""
    pass


class LoaderError(ETLError):
    """Raised when data loading fails."""
    pass


class ValidationError(ETLError):
    """Raised when data validation fails."""
    pass
