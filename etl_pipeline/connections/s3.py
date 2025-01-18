import os
import logging
from pathlib import Path
import boto3
from botocore.exceptions import ClientError

from etl_pipeline.exceptions import S3OperationError

logger = logging.getLogger(__name__)

class S3Connector:
    """Handles connections and operations with AWS S3."""
    
    def __init__(self, bucket_name: str, region_name: str = "us-east-1", profile_name: str = None):
        self.bucket_name = bucket_name
        self.region_name = region_name
        
        try:
            session = boto3.Session(profile_name=profile_name, region_name=region_name)
            self.client = session.client('s3')
            logger.info(f"Initialized S3 connector for bucket: {bucket_name}")
        except Exception as e:
            logger.error(f"Failed to initialize S3 client: {e}")
            raise S3OperationError(f"Initialization failed: {e}")

    def download_file(self, object_key: str, destination_path: str) -> bool:
        """
        Downloads a file from S3 to the local filesystem.
        """
        try:
            dest_path = Path(destination_path)
            # FIX: Ensure parent directories exist before downloading to prevent FileNotFoundError
            dest_path.parent.mkdir(parents=True, exist_ok=True)

            logger.debug(f"Downloading {object_key} to {destination_path}")
            self.client.download_file(self.bucket_name, object_key, str(destination_path))
            logger.info(f"Successfully downloaded {object_key}")
            return True
        except ClientError as e:
            logger.error(f"S3 ClientError downloading {object_key}: {e}")
            raise S3OperationError(f"Failed to download {object_key}: {e}")
        except Exception as e:
            logger.error(f"Unexpected error downloading {object_key}: {e}")
            raise S3OperationError(f"Unexpected error: {e}")

    def upload_file(self, file_path: str, object_key: str) -> bool:
        """
        Uploads a local file to S3.
        """
        if not os.path.exists(file_path):
            raise S3OperationError(f"File not found: {file_path}")
            
        try:
            logger.debug(f"Uploading {file_path} to {object_key}")
            self.client.upload_file(file_path, self.bucket_name, object_key)
            logger.info(f"Successfully uploaded {object_key}")
            return True
        except ClientError as e:
            logger.error(f"S3 ClientError uploading {file_path}: {e}")
            raise S3OperationError(f"Failed to upload {file_path}: {e}")
