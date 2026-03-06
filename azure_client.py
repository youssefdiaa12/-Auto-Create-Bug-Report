"""
Azure DevOps API Client for interacting with Azure DevOps services.
"""

import requests
from typing import Any, Dict, List, Optional
from config import Config


class AzureDevOpsClient:
    """Client for making requests to Azure DevOps REST API."""

    def __init__(self, config: Config):
        """Initialize the Azure DevOps client with configuration."""
        self.config = config
        self.headers = config.auth_header

    def get(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Make a GET request to Azure DevOps API.

        Args:
            endpoint: API endpoint path
            params: Optional query parameters

        Returns:
            JSON response as dictionary

        Raises:
            requests.HTTPError: If the request fails
        """
        url = self.config.get_api_url(endpoint)
        response = requests.get(url, headers=self.headers, params=params)
        response.raise_for_status()
        return response.json()

    def get_all(self, endpoint: str, value_key: str = "value") -> List[Dict]:
        """
        Make a GET request and extract all items from the response.

        Args:
            endpoint: API endpoint path
            value_key: Key to extract items from response

        Returns:
            List of items from the response
        """
        data = self.get(endpoint)
        return data.get(value_key, [])
