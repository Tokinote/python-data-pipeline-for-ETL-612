class ETLError(Exception):
    """Base exception for all ETL pipeline errors."""
    pass


class ConfigurationError(ETLError):
    """Raised when there is a configuration issue."""
    pass


class ExtractorError(ETLError):
    """Raised when an error occurs during data extraction."""
    pass


class TransformerError(ETLError):
    """Raised when an error occurs during data transformation."""
    pass


class LoaderError(ETLError):
    """Raised when an error occurs during data loading."""
    pass


class ValidationError(ETLError):
    """Raised when data validation fails."""
    pass
