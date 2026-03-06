"""
Service for interacting with Azure DevOps Test Suites.
"""

from typing import Any, Dict, List
from azure_client import AzureDevOpsClient


class TestSuiteService:
    """Service for fetching Test Suites from Azure DevOps."""

    def __init__(self, client: AzureDevOpsClient):
        """Initialize the Test Suite service with an Azure DevOps client."""
        self.client = client

    def get_by_plan(self, plan_id: int) -> List[Dict[str, Any]]:
        """
        Fetch all Test Suites for a given Test Plan.

        The API returns all suites in a flat list. Each suite may have
        a parentSuite reference indicating hierarchy, but all suites are
        returned in a single response.

        Args:
            plan_id: The Test Plan ID

        Returns:
            List of all Test Suite dictionaries (including nested suites)
        """
        endpoint = f"_apis/testplan/Plans/{plan_id}/suites"
        return self.client.get_all(endpoint)
