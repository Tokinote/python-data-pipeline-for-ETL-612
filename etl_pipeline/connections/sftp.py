import paramiko
import logging
from pathlib import Path
from typing import List
from etl_pipeline.exceptions import ConnectionError

logger = logging.getLogger(__name__)

class SFTPConnection:
    """Establishes and manages an SFTP connection for the ETL pipeline."""
    
    def __init__(self, host: str, port: int, username: str, password: str = None, key_file: str = None):
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.key_file = key_file
        self.client = None
        self.sftp = None

    def connect(self) -> None:
        """Establish the SSH and SFTP connections."""
        try:
            self.client = paramiko.SSHClient()
            self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            
            if self.key_file:
                self.client.connect(
                    self.host, 
                    port=self.port, 
                    username=self.username, 
                    key_filename=self.key_file
                )
            else:
                self.client.connect(
                    self.host, 
                    port=self.port, 
                    username=self.username, 
                    password=self.password
                )
                
            self.sftp = self.client.open_sftp()
            logger.info(f"Successfully connected to SFTP server at {self.host}:{self.port}")
        except Exception as e:
            logger.error(f"Failed to connect to SFTP server: {e}")
            raise ConnectionError(f"SFTP connection failed: {e}")

    def disconnect(self) -> None:
        """Close the SFTP and SSH connections."""
        if self.sftp:
            self.sftp.close()
        if self.client:
            self.client.close()
        logger.info("SFTP connection closed.")
        
    def list_files(self, remote_path: str) -> List[str]:
        """List files in a given remote directory."""
        if not self.sftp:
            raise ConnectionError("SFTP client is not connected.")
            
        try:
            return self.sftp.listdir(remote_path)
        except Exception as e:
            logger.error(f"Error listing files at {remote_path}: {e}")
            raise

    def download_file(self, remote_path: str, local_path: str) -> None:
        """Download a file from the remote SFTP server to a local path."""
        if not self.sftp:
            raise ConnectionError("SFTP client is not connected.")
            
        try:
            # Ensure local directory exists
            Path(local_path).parent.mkdir(parents=True, exist_ok=True)
            
            self.sftp.get(remote_path, local_path)
            logger.info(f"Downloaded {remote_path} to {local_path}")
        except Exception as e:
            logger.error(f"Failed to download file {remote_path}: {e}")
            raise

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()
