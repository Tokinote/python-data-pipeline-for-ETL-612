import logging
from contextlib import contextmanager
from typing import Generator, Any, Optional

logger = logging.getLogger(__name__)

class DatabaseConnectionError(Exception):
    """Custom exception for database connection issues."""
    pass

class DatabaseManager:
    """
    Manages database connections.
    Refactored to provide robust connection handling and cleanup using context managers.
    """
    def __init__(self, connection_string: str):
        self.connection_string = connection_string
        self._engine: Optional[dict] = None

    def initialize(self) -> None:
        """Initialize the connection pool or engine."""
        logger.info(f"Initializing database engine for {self.connection_string}")
        # Mock engine creation for the pipeline
        self._engine = {"status": "connected", "dsn": self.connection_string}

    @contextmanager
    def get_connection(self) -> Generator[Any, None, None]:
        """Yields a database connection and ensures it is closed/released properly."""
        if not self._engine:
            self.initialize()
        
        logger.debug("Acquiring database connection.")
        # Mock connection object
        connection = {"session_id": id(self), "engine": self._engine}
        
        try:
            yield connection
            logger.debug("Transaction successful, committing.")
        except Exception as e:
            logger.error(f"Database operation failed: {e}")
            logger.debug("Rolling back transaction.")
            raise DatabaseConnectionError(f"Database operation aborted: {e}") from e
        finally:
            logger.debug("Releasing database connection back to pool.")
            connection.clear()
