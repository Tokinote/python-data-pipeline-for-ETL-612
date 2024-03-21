import logging
import argparse
import pandas as pd
from typing import Optional

# Configure logging best practices
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

class ETLPipeline:
    """
    Core ETL Pipeline class demonstrating extraction, transformation, and loading.
    """

    def __init__(self, source_path: str, target_path: str):
        self.source_path = source_path
        self.target_path = target_path
        self.data: Optional[pd.DataFrame] = None

    def extract(self) -> None:
        """Extracts data from the source location."""
        logger.info(f"Extracting data from {self.source_path}...")
        # Mocking extraction using pandas for demonstration
        self.data = pd.DataFrame({
            "id": [1, 2, 3, 4],
            "category": ["A", "B", "A", "C"],
            "value": [10.5, 20.1, 15.0, 8.4]
        })
        logger.info(f"Successfully extracted {len(self.data)} rows.")

    def transform(self) -> None:
        """Applies business logic and transforms the extracted data."""
        logger.info("Starting data transformation...")
        if self.data is None or self.data.empty:
            raise ValueError("No data to transform. Please run extract() first.")
        
        # Example transformation: standardize categories and calculate a new metric
        self.data['category'] = self.data['category'].str.lower()
        self.data['adjusted_value'] = self.data['value'] * 1.1
        logger.info("Transformation complete.")

    def load(self) -> None:
        """Loads the transformed data into the target destination."""
        logger.info(f"Loading data to {self.target_path}...")
        if self.data is None:
            raise ValueError("No data available to load.")
        
        # In a real scenario, this would write to a DB or file: 
        # self.data.to_csv(self.target_path, index=False)
        logger.info(f"Data payload ready for {self.target_path}:\n{self.data.head()}")
        logger.info("Load phase successfully completed.")

    def run(self) -> None:
        """Executes the full Extract, Transform, and Load lifecycle."""
        logger.info("Initializing ETL Pipeline run.")
        self.extract()
        self.transform()
        self.load()
        logger.info("ETL Pipeline finished successfully.")


if __name__ == "__main__":
    # Setup command-line argument parsing
    parser = argparse.ArgumentParser(description="Run the ETL-612 Data Pipeline")
    parser.add_argument("--source", type=str, default="s3://bucket/input.csv", help="Path to source data")
    parser.add_argument("--target", type=str, default="db://schema/table", help="Path to target destination")
    
    args = parser.parse_args()

    # Instantiate and run pipeline
    pipeline = ETLPipeline(source_path=args.source, target_path=args.target)
    pipeline.run()
