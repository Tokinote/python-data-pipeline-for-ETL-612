import logging
from contextlib import contextmanager
from typing import Iterator, Optional, Any

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.exc import SQLAlchemyError

from etl_pipeline.exceptions import DatabaseConnectionError

logger = logging.getLogger(__name__)

class DatabaseConnection:
    """Manages database connections and provides transactional session scopes."""

    def __init__(self, connection_uri: str, pool_size: int = 5, max_overflow: int = 10):
        self.connection_uri = connection_uri
        self.pool_size = pool_size
        self.max_overflow = max_overflow
        self._engine: Optional[Engine] = None
        self._session_factory: Optional[sessionmaker] = None

    def connect(self) -> None:
        """Initializes the SQLAlchemy engine and session factory."""
        if self._engine is not None:
            return

        try:
            self._engine = create_engine(
                self.connection_uri,
                pool_size=self.pool_size,
                max_overflow=self.max_overflow,
                pool_pre_ping=True
            )
            self._session_factory = sessionmaker(bind=self._engine)
            logger.info("Database connection engine created successfully.")
        except SQLAlchemyError as e:
            logger.error("Failed to create database engine: %s", e)
            raise DatabaseConnectionError(f"Database connection failed: {e}") from e

    @contextmanager
    def session_scope(self) -> Iterator[Session]:
        """
        Provide a transactional scope around a series of operations.
        Automatically commits on success or rolls back on exception.
        """
        if self._session_factory is None:
            self.connect()
            
        # We know it's not None here because connect() guarantees it or raises an error
        session = self._session_factory()
        try:
            yield session
            session.commit()
        except Exception as e:
            session.rollback()
            logger.error("Transaction failed, rolling back. Error: %s", e)
            raise
        finally:
            session.close()

    def disconnect(self) -> None:
        """Disposes of the database engine and closes connections."""
        if self._engine:
            self._engine.dispose()
            self._engine = None
            self._session_factory = None
            logger.info("Database connection engine disposed.")
