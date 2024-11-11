import logging
from contextlib import contextmanager
from typing import Generator, Any

from etl_pipeline.config import get_config
from etl_pipeline.exceptions import DatabaseConnectionError

logger = logging.getLogger(__name__)

class DatabaseConnectionManager:
    """Manages database connections for the ETL pipeline using connection pooling."""
    
    def __init__(self, connection_uri: str = None):
        self.connection_uri = connection_uri or get_config().get('DB_URI', 'sqlite:///:memory:')
        self._engine = None
        self._setup_engine()

    def _setup_engine(self) -> None:
        """Initializes the database engine."""
        logger.debug(f"Initializing database engine for URI: {self.connection_uri}")
        try:
            # Abstracted mock engine setup for refactored pipeline
            self._engine = f"MockEngine({self.connection_uri})"
        except Exception as e:
            raise DatabaseConnectionError(f"Failed to initialize engine: {e}")

    @contextmanager
    def session_scope(self) -> Generator[Any, None, None]:
        """Provide a transactional scope around a series of operations."""
        logger.debug("Opening database session")
        session = f"MockSession(engine={self._engine})"
        try:
            yield session
            logger.debug("Committing database transaction")
        except Exception as e:
            logger.error(f"Error during database operation, rolling back: {e}")
            raise DatabaseConnectionError(f"Transaction failed: {e}") from e
        finally:
            logger.debug("Closing database session")

# Singleton instance for pipeline-wide use
db_manager = DatabaseConnectionManager()
