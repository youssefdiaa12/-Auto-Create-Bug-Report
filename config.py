"""
Configuration settings for Azure DevOps Bug Report Generator.
"""

import os


class Config:
    """Configuration class for Azure DevOps connection and settings."""

    def __init__(self):
        """Initialize configuration from environment variables."""
        self.org = os.environ.get("ADO_ORG")
        self.project = os.environ.get("ADO_PROJECT")
        self.pat = os.environ.get("ADO_PAT")

        if not all([self.org, self.project, self.pat]):
            raise ValueError(
                "Missing required environment variables: "
                "ADO_ORG, ADO_PROJECT, ADO_PAT"
            )

        self.base_url = f"https://dev.azure.com/{self.org}/{self.project}"
        self.api_version = "7.0"
        self.reports_dir = "reports"

    @property
    def auth_header(self) -> dict:
        """Generate authorization header for Azure DevOps API."""
        import base64
        auth = base64.b64encode(f":{self.pat}".encode()).decode()
        return {
            "Content-Type": "application/json",
            "Authorization": f"Basic {auth}"
        }

    def get_api_url(self, endpoint: str) -> str:
        """Build full API URL with version."""
        return f"{self.base_url}/{endpoint}?api-version={self.api_version}"
