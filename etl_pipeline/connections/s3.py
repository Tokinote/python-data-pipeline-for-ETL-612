import boto3
from botocore.exceptions import ClientError
from typing import Dict, Any, List
from etl_pipeline.utils.logger import get_logger
from etl_pipeline.exceptions import ConnectionError

logger = get_logger(__name__)

class S3Connection:
    """Manages connections and operations with AWS S3."""
    
    def __init__(self, aws_access_key_id: str, aws_secret_access_key: str, region_name: str = 'us-east-1'):
        self.aws_access_key_id = aws_access_key_id
        self.aws_secret_access_key = aws_secret_access_key
        self.region_name = region_name
        self.client = None
        self.connect()

    def connect(self) -> None:
        try:
            self.client = boto3.client(
                's3',
                aws_access_key_id=self.aws_access_key_id,
                aws_secret_access_key=self.aws_secret_access_key,
                region_name=self.region_name
            )
            logger.info("Successfully established S3 client connection.")
        except Exception as e:
            logger.error(f"Failed to connect to S3: {str(e)}")
            raise ConnectionError(f"S3 connection failed: {str(e)}")

    def get_object(self, bucket: str, key: str) -> Dict[str, Any]:
        """Retrieves an object from S3."""
        try:
            logger.debug(f"Fetching object {key} from bucket {bucket}")
            return self.client.get_object(Bucket=bucket, Key=key)
        except ClientError as e:
            logger.error(f"Error fetching object from S3: {e}")
            raise

    def list_objects(self, bucket: str, prefix: str = '') -> List[Dict[str, Any]]:
        """Lists objects in an S3 bucket with a specific prefix."""
        try:
            response = self.client.list_objects_v2(Bucket=bucket, Prefix=prefix)
            return response.get('Contents', [])
        except ClientError as e:
            logger.error(f"Error listing objects in S3: {e}")
            raise
