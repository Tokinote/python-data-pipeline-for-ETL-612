import logging
from contextlib import contextmanager
from typing import Generator, Any

logger = logging.getLogger(__name__)

class DatabaseConnection:
    def __init__(self, connection_url: str):
        self.connection_url = connection_url
        self._conn = None

    def connect(self) -> None:
        if not self._conn:
            logger.debug(f"Connecting to database: {self.connection_url}")
            # Mocking actual DB driver connection
            self._conn = {"status": "connected", "transaction_active": False}

    def disconnect(self) -> None:
        if self._conn:
            logger.debug("Closing database connection.")
            self._conn = None

    @contextmanager
    def session(self) -> Generator[Any, None, None]:
        """
        Provide a transactional scope around a series of operations.
        """
        self.connect()
        self._conn["transaction_active"] = True
        try:
            yield self._conn
            # Mock commit
            self._conn["transaction_active"] = False
        except Exception as e:
            logger.error(f"Database error during session, rolling back: {str(e)}")
            # Mock rollback
            self._conn["transaction_active"] = False
            raise
        finally:
            self.disconnect()
