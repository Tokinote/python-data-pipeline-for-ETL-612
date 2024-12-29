import boto3
from typing import Optional, Any, List
from botocore.exceptions import ClientError
from etl_pipeline.utils.logger import get_logger
from etl_pipeline.exceptions import ConnectionError

logger = get_logger(__name__)

class S3Connection:
    """Handles connection and operations with AWS S3."""
    
    def __init__(
        self, 
        bucket_name: str, 
        region_name: str = 'us-east-1', 
        aws_access_key_id: Optional[str] = None, 
        aws_secret_access_key: Optional[str] = None
    ):
        self.bucket_name = bucket_name
        self.region_name = region_name
        try:
            self.client = boto3.client(
                's3',
                region_name=region_name,
                aws_access_key_id=aws_access_key_id,
                aws_secret_access_key=aws_secret_access_key
            )
            logger.info(f"Initialized S3 connection to bucket: {bucket_name}")
        except Exception as e:
            logger.error(f"Failed to initialize S3 connection: {e}")
            raise ConnectionError(f"S3 init failed: {e}")

    def get_object_stream(self, key: str) -> Any:
        """Retrieve a streaming body for an object in S3."""
        try:
            logger.info(f"Fetching object {key} from {self.bucket_name}")
            response = self.client.get_object(Bucket=self.bucket_name, Key=key)
            return response['Body']
        except ClientError as e:
            logger.error(f"Error fetching object {key}: {e}")
            raise ConnectionError(f"S3 get_object failed: {e}")

    def list_objects(self, prefix: str = '') -> List[str]:
        """List objects in the bucket with a given prefix."""
        try:
            response = self.client.list_objects_v2(Bucket=self.bucket_name, Prefix=prefix)
            return [obj['Key'] for obj in response.get('Contents', [])]
        except ClientError as e:
            logger.error(f"Error listing objects with prefix '{prefix}': {e}")
            raise ConnectionError(f"S3 list_objects failed: {e}")
