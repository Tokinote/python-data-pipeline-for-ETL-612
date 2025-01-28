import requests
import logging
import time
from typing import Dict, Any, Optional
from etl_pipeline.exceptions import ConnectionError, RateLimitExceededError, APITimeoutError

logger = logging.getLogger(__name__)

class APIClient:
    """Client for connecting to external REST APIs."""

    def __init__(self, base_url: str, headers: Optional[Dict[str, str]] = None, timeout: int = 30):
        self.base_url = base_url.rstrip('/')
        self.headers = headers or {}
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None, retries: int = 3) -> Dict[str, Any]:
        """Perform a GET request with retry logic for rate limits and timeouts."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        attempt = 0

        while attempt < retries:
            try:
                response = self.session.get(url, params=params, timeout=self.timeout)

                if response.status_code == 429:
                    retry_after = int(response.headers.get("Retry-After", 2))
                    logger.warning(f"Rate limit exceeded for {url}. Retrying in {retry_after} seconds...")
                    time.sleep(retry_after)
                    attempt += 1
                    continue
                    
                response.raise_for_status()
                return response.json()
                
            except requests.exceptions.Timeout as e:
                logger.error(f"Timeout connecting to {url}: {e}")
                raise APITimeoutError(f"Request to {url} timed out after {self.timeout}s.") from e
            except requests.exceptions.RequestException as e:
                logger.error(f"Error connecting to {url}: {e}")
                raise ConnectionError(f"API request failed: {e}") from e

        raise RateLimitExceededError(f"Max retries ({retries}) exceeded for {url} due to rate limiting.")
        
    def close(self):
        """Close the underlying requests session."""
        self.session.close()
