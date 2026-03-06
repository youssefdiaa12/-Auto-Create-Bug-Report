"""
Service for interacting with Azure DevOps Test Cases.
"""

from typing import Any, Dict, List
from azure_client import AzureDevOpsClient


class TestCaseService:
    """Service for fetching Test Cases from Azure DevOps."""

    def __init__(self, client: AzureDevOpsClient):
        """Initialize the Test Case service with an Azure DevOps client."""
        self.client = client

    def get_by_suite(self, plan_id: int, suite_id: int) -> List[Dict[str, Any]]:
        """
        Fetch all Test Cases in a given Test Suite.

        The API returns test cases with workItem nested inside.
        Structure: { workItem: { id, name, workItemFields: [...] } }

        Args:
            plan_id: The Test Plan ID
            suite_id: The Test Suite ID

        Returns:
            List of Test Case dictionaries
        """
        endpoint = f"_apis/testplan/Plans/{plan_id}/Suites/{suite_id}/TestCase"
        return self.client.get_all(endpoint)

    def get_test_case_id(self, test_case_data: Dict[str, Any]) -> int:
        """
        Extract test case ID from API response.

        The test case ID is nested inside the 'workItem' object.

        Args:
            test_case_data: Test case dictionary from API

        Returns:
            Test case ID
        """
        return test_case_data.get("workItem", {}).get("id")

    def get_test_case_name(self, test_case_data: Dict[str, Any]) -> str:
        """
        Extract test case name from API response.

        Args:
            test_case_data: Test case dictionary from API

        Returns:
            Test case name
        """
        return test_case_data.get("workItem", {}).get("name", "")

    def get_work_item(self, work_item_id: int) -> Dict[str, Any]:
        """
        Fetch a Work Item with its relations from Azure DevOps.

        Args:
            work_item_id: The Work Item ID

        Returns:
            Work Item dictionary with relations
        """
        endpoint = f"_apis/wit/workitems/{work_item_id}"
        # Use $expand to include relations in the response
        return self.client.get(endpoint, params={"$expand": "relations"})
