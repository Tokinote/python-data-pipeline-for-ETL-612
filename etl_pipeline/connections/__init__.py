"""
Connection managers for the ETL pipeline.
Provides structured access to databases, APIs, and cloud storage.
"""

from etl_pipeline.connections.database import DatabaseConnection
from etl_pipeline.connections.api import APIConnection
from etl_pipeline.connections.s3 import S3Connection

__all__ = [
    'DatabaseConnection',
    'APIConnection',
    'S3Connection'
]
