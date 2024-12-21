import boto3
from botocore.exceptions import ClientError
from etl_pipeline.exceptions import ConnectionError
from etl_pipeline.utils.logger import get_logger

logger = get_logger(__name__)

class S3Connection:
    def __init__(self, bucket_name: str, region_name: str = "us-east-1", aws_access_key_id: str = None, aws_secret_access_key: str = None):
        self.bucket_name = bucket_name
        try:
            self.client = boto3.client(
                's3',
                region_name=region_name,
                aws_access_key_id=aws_access_key_id,
                aws_secret_access_key=aws_secret_access_key
            )
            logger.info(f"Initialized S3 connection for bucket: {bucket_name}")
        except Exception as e:
            logger.error(f"Failed to initialize S3 client: {e}")
            raise ConnectionError(f"S3 client initialization failed: {e}")

    def list_objects(self, prefix: str = "") -> list:
        """List objects in the S3 bucket with the given prefix."""
        try:
            response = self.client.list_objects_v2(Bucket=self.bucket_name, Prefix=prefix)
            return [item['Key'] for item in response.get('Contents', [])]
        except ClientError as e:
            logger.error(f"Error listing objects in S3: {e}")
            raise ConnectionError(f"Failed to list objects in bucket {self.bucket_name}: {e}")

    def get_object(self, key: str) -> bytes:
        """Retrieve the contents of an object from S3."""
        try:
            response = self.client.get_object(Bucket=self.bucket_name, Key=key)
            return response['Body'].read()
        except ClientError as e:
            logger.error(f"Error getting object {key} from S3: {e}")
            raise ConnectionError(f"Failed to get object {key}: {e}")
