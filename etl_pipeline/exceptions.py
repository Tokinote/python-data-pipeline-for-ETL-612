class ETLPipelineError(Exception):
    """Base exception for all ETL pipeline errors."""
    pass

class ConfigurationError(ETLPipelineError):
    """Raised when there is an invalid configuration."""
    pass

class ExtractionError(ETLPipelineError):
    """Raised when an error occurs during the data extraction phase."""
    pass

class FileNotReadableError(ExtractionError):
    """Raised when a source file cannot be read or located."""
    pass

class TransformationError(ETLPipelineError):
    """Raised when an error occurs during the data transformation phase."""
    pass

class LoadError(ETLPipelineError):
    """Raised when an error occurs during the data loading phase."""
    pass
