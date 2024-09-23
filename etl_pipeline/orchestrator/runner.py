import logging
from typing import List, Any
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)

class PipelineRunner:
    """
    Orchestrates the execution of the ETL pipeline components.
    """
    def __init__(self, extractor: Any, transformers: List[Any], loader: Any):
        self.extractor = extractor
        self.transformers = transformers
        self.loader = loader

    def run(self) -> None:
        logger.info("Starting pipeline execution")
        try:
            # Extract
            logger.info(f"Running extractor: {self.extractor.__class__.__name__}")
            data = self.extractor.extract()
            
            # Transform
            for transformer in self.transformers:
                logger.info(f"Running transformer: {transformer.__class__.__name__}")
                data = transformer.transform(data)
                
            # Load
            logger.info(f"Running loader: {self.loader.__class__.__name__}")
            self.loader.load(data)
            
            logger.info("Pipeline execution completed successfully")
            
        except Exception as e:
            logger.error(f"Pipeline execution failed: {str(e)}")
            raise
