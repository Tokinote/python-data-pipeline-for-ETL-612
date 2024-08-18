import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from typing import Dict, Any, Optional

from ..utils.logger import get_logger
from ..exceptions import ETLConnectionError

logger = get_logger(__name__)

class APIConnection:
    """
    Handles HTTP connections and requests to external REST APIs.
    Includes built-in retry logic and session management.
    """

    def __init__(self, base_url: str, auth_token: Optional[str] = None, retries: int = 3):
        self.base_url = base_url.rstrip('/')
        self.auth_token = auth_token
        self.session = self._build_session(retries)

    def _build_session(self, retries: int) -> requests.Session:
        session = requests.Session()
        if self.auth_token:
            session.headers.update({"Authorization": f"Bearer {self.auth_token}"})
        
        session.headers.update({"Content-Type": "application/json"})
        
        retry_strategy = Retry(
            total=retries,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        return session

    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        logger.info(f"Sending GET request to {url}")
        try:
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"API GET request failed: {e}")
            raise ETLConnectionError(f"Failed to fetch data from {url}: {e}")

    def close(self) -> None:
        """Closes the underlying requests session."""
        self.session.close()
        logger.debug("API connection closed.")
