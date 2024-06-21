class ETLPipelineError(Exception):
    """Base exception for the ETL pipeline."""
    pass

class ConfigurationError(ETLPipelineError):
    """Raised when there is a configuration issue."""
    pass

class ValidationError(ETLPipelineError):
    """Raised when data validation fails."""
    pass

class ExtractionError(ETLPipelineError):
    """Raised when data extraction fails."""
    pass

class TransformationError(ETLPipelineError):
    """Raised when data transformation fails."""
    pass

class LoadError(ETLPipelineError):
    """Raised when data loading fails."""
    pass
