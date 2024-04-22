import logging
from abc import ABC, abstractmethod
from typing import Any

logger = logging.getLogger(__name__)

class BaseLoader(ABC):
    """Abstract base class for all data loaders."""

    @abstractmethod
    def load(self, data: Any) -> None:
        """Load the transformed data to the target destination."""
        pass

class ConsoleLoader(BaseLoader):
    """A simple loader that outputs data to the console for testing."""

    def load(self, data: Any) -> None:
        logger.info("Loading data to console output.")
        if isinstance(data, list):
            for item in data:
                print(item)
        else:
            print(data)
        logger.info("Data load complete.")
