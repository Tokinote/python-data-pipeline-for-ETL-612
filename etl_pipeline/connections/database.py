import logging
import sqlite3
from contextlib import contextmanager
from typing import Iterator, Optional

logger = logging.getLogger(__name__)

class DatabaseConnection:
    """Manages database connections for extraction and loading processes."""
    
    def __init__(self, connection_string: str):
        self.connection_string = connection_string
        self._conn: Optional[sqlite3.Connection] = None

    def connect(self) -> None:
        """Establish a connection to the database."""
        try:
            self._conn = sqlite3.connect(self.connection_string)
            self._conn.row_factory = sqlite3.Row
            logger.debug(f"Connected to database: {self.connection_string}")
        except sqlite3.Error as e:
            logger.error(f"Failed to connect to {self.connection_string}: {e}")
            raise ConnectionError(f"Database connection failed: {e}")

    def disconnect(self) -> None:
        """Close the database connection."""
        if self._conn:
            self._conn.close()
            logger.debug("Database connection closed.")
            self._conn = None

    @contextmanager
    def session(self) -> Iterator[sqlite3.Connection]:
        """Provide a transactional scope around a series of operations."""
        if not self._conn:
            self.connect()
        
        try:
            yield self._conn
        except Exception as e:
            if self._conn:
                self._conn.rollback()
            logger.error(f"Transaction failed, rolled back: {e}")
            raise
        finally:
            self.disconnect()
