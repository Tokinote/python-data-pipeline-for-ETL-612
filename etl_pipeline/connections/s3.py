import boto3
from botocore.exceptions import ClientError
from typing import Optional, Any, Dict

from etl_pipeline.utils.logger import get_logger
from etl_pipeline.exceptions import ConnectionError

logger = get_logger(__name__)

class S3Connection:
    """Connection manager for AWS S3."""
    
    def __init__(self, region_name: str, aws_access_key_id: Optional[str] = None, aws_secret_access_key: Optional[str] = None):
        self.region_name = region_name
        self.aws_access_key_id = aws_access_key_id
        self.aws_secret_access_key = aws_secret_access_key
        self.client = None
        self.resource = None
        
    def connect(self) -> None:
        """Establish connection to S3."""
        try:
            session_kwargs = {'region_name': self.region_name}
            if self.aws_access_key_id and self.aws_secret_access_key:
                session_kwargs['aws_access_key_id'] = self.aws_access_key_id
                session_kwargs['aws_secret_access_key'] = self.aws_secret_access_key
                
            session = boto3.Session(**session_kwargs)
            self.client = session.client('s3')
            self.resource = session.resource('s3')
            logger.info("Successfully established S3 connection")
        except Exception as e:
            logger.error(f"Failed to connect to S3: {str(e)}")
            raise ConnectionError(f"S3 connection failed: {str(e)}")
            
    def get_client(self) -> Any:
        """Return the S3 client, connecting if necessary."""
        if not self.client:
            self.connect()
        return self.client
        
    def get_resource(self) -> Any:
        """Return the S3 resource, connecting if necessary."""
        if not self.resource:
            self.connect()
        return self.resource

    def disconnect(self) -> None:
        """Close S3 connection."""
        self.client = None
        self.resource = None
        logger.info("S3 connection closed")
