"""
Service for interacting with Azure DevOps Test Plans.
"""

from typing import Any, Dict, List
from azure_client import AzureDevOpsClient


class TestPlanService:
    """Service for fetching Test Plans from Azure DevOps."""

    def __init__(self, client: AzureDevOpsClient):
        """Initialize the Test Plan service with an Azure DevOps client."""
        self.client = client

    def get_all(self) -> List[Dict[str, Any]]:
        """
        Fetch all Test Plans from Azure DevOps.

        Returns:
            List of Test Plan dictionaries
        """
        return self.client.get_all("_apis/testplan/plans")

    def get_by_end_date(self, end_date: str) -> List[Dict[str, Any]]:
        """
        Fetch Test Plans that end on a specific date.

        Args:
            end_date: The end date to filter by (ISO format: YYYY-MM-DD)

        Returns:
            List of Test Plans ending on the specified date
        """
        plans = self.get_all()
        plans_list = []
        for plan in plans:
            plan_details = self.client.get(f"_apis/testplan/Plans/{plan['id']}")
            if plan_details.get("endDate", "").startswith(end_date):
                plans_list.append(plan_details)
        return plans_list
