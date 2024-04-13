class ETLError(Exception):
    """Base exception for ETL pipeline errors."""
    pass


class ConfigError(ETLError):
    """Raised when there is a configuration error."""
    pass


class DataExtractionError(ETLError):
    """Raised when an error occurs during data extraction."""
    pass
