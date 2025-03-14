import boto3
from botocore.exceptions import ClientError
import logging

logger = logging.getLogger(__name__)

class S3Connection:
    def __init__(self, bucket_name: str, region_name: str = "us-east-1", aws_access_key_id: str = None, aws_secret_access_key: str = None):
        self.bucket_name = bucket_name
        self.region_name = region_name
        
        client_kwargs = {"region_name": region_name}
        if aws_access_key_id and aws_secret_access_key:
            client_kwargs["aws_access_key_id"] = aws_access_key_id
            client_kwargs["aws_secret_access_key"] = aws_secret_access_key
            
        try:
            self.client = boto3.client('s3', **client_kwargs)
            logger.info(f"Successfully initialized S3 client for bucket {self.bucket_name}")
        except Exception as e:
            logger.error(f"Failed to initialize S3 client: {e}")
            raise

    def download_file(self, object_key: str, download_path: str) -> bool:
        try:
            self.client.download_file(self.bucket_name, object_key, download_path)
            logger.info(f"Successfully downloaded {object_key} to {download_path}")
            return True
        except ClientError as e:
            logger.error(f"Failed to download {object_key} from {self.bucket_name}: {e}")
            return False

    def list_files(self, prefix: str = "") -> list:
        """List files in the S3 bucket with a specific prefix."""
        files = []
        try:
            paginator = self.client.get_paginator('list_objects_v2')
            pages = paginator.paginate(Bucket=self.bucket_name, Prefix=prefix)
            
            for page in pages:
                if 'Contents' in page:
                    for obj in page['Contents']:
                        files.append(obj['Key'])
            return files
        except ClientError as e:
            logger.error(f"Error listing files in bucket {self.bucket_name}: {e}")
            return files
