"""
Custom exceptions for the ETL pipeline.
"""

class ETLError(Exception):
    """Base exception for all ETL pipeline errors."""
    pass

class ConfigurationError(ETLError):
    """Raised when there is a configuration issue or missing required settings."""
    pass

class DatabaseConnectionError(ETLError):
    """Raised when a database connection cannot be established or drops unexpectedly."""
    pass

class ExtractionError(ETLError):
    """Raised when data extraction from a source fails."""
    pass

class TransformationError(ETLError):
    """Raised when data transformation rules fail to apply."""
    pass

class LoadError(ETLError):
    """Raised when loading data to the destination fails."""
    pass

class ValidationError(ETLError):
    """Raised when data validation checks fail."""
    pass
