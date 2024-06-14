class ETLPipelineError(Exception):
    """Base exception for all ETL pipeline errors."""
    pass

class ConfigurationError(ETLPipelineError):
    """Raised when there is an issue with pipeline configuration."""
    pass

class ValidationError(ETLPipelineError):
    """Raised when data validation fails."""
    pass

class ExtractionError(ETLPipelineError):
    """Raised when an error occurs during the data extraction phase."""
    pass
