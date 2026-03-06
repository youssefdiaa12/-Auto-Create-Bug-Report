"""
Bug Extractor for extracting linked bugs from Test Cases.
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional
from services.test_case_service import TestCaseService


@dataclass
class Bug:
    """Data class representing a Bug work item."""
    id: str
    title: str
    state: str
    severity: str
    assigned_to: str
    linked_test_case: str
    test_suite: str
    url: str = ""

    def to_dict(self) -> Dict[str, str]:
        """Convert Bug to dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "state": self.state,
            "severity": self.severity,
            "assigned_to": self.assigned_to,
            "linked_test_case": self.linked_test_case,
            "test_suite": self.test_suite,
            "url": self.url
        }


class BugExtractor:
    """Extracts bug information from Test Cases in Azure DevOps."""

    # Link types to check for related bugs
    RELEVANT_LINK_TYPES = [
        "System.LinkTypes.Related",
        "System.LinkTypes.Hierarchy",
        "System.LinkTypes.Dependency"
    ]

    def __init__(self, test_case_service: TestCaseService, org: str, project: str):
        """Initialize the Bug Extractor with a Test Case service."""
        self.test_case_service = test_case_service
        self.org = org
        self.project = project
        self._base_url = f"https://dev.azure.com/{org}/{project}"

    def extract_from_test_case(
        self,
        test_case_id: int,
        test_case_name: str = "",
        suite_name: str = ""
    ) -> List[Bug]:
        """
        Extract bugs linked to a specific Test Case.

        Args:
            test_case_id: The Test Case ID
            test_case_name: Optional name of the test case
            suite_name: Optional name of the test suite

        Returns:
            List of Bug objects linked to the test case
        """
        bugs = []

        try:
            work_item = self.test_case_service.get_work_item(test_case_id)
        except Exception:
            return bugs

        relations = work_item.get("relations", [])
        fields = work_item.get("fields", {})

        for relation in relations:
            # Extract work item ID from the relation URL
            # URL format: https://dev.azure.com/org/project/_apis/wit/workitems/{id}
            url = relation.get("url", "")
            
            if not url:
                continue
            
            # Extract the work item ID from the URL
            try:
                bug_id = self._extract_bug_id(url)
            except (IndexError, ValueError):
                continue
            
            # Skip if not a valid numeric ID
            if not bug_id or not bug_id.isdigit():
                continue
            
            # Fetch the work item to check if it's a bug
            try:
                work_item = self.test_case_service.get_work_item(int(bug_id))
            except Exception:
                continue
            
            work_item_type = work_item.get("fields", {}).get("System.WorkItemType", "")
            
            if work_item_type.lower() == "bug":
                bug = self._fetch_bug_details(
                    bug_id,
                    test_case_name or str(test_case_id),
                    suite_name
                )
                if bug:
                    bugs.append(bug)

        return bugs

    def _is_bug_link(self, relation: Dict[str, Any]) -> bool:
        """
        Check if a relation points to a Bug work item.

        Args:
            relation: The relation dictionary

        Returns:
            True if the relation is a bug link
        """
        url = relation.get("url", "").lower()
        return "bug" in url

    def _extract_bug_id(self, url: str) -> str:
        """
        Extract bug ID from the relation URL.

        Args:
            url: The relation URL

        Returns:
            Bug ID as string
        """
        return url.split("/")[-1]

    def _fetch_bug_details(
        self,
        bug_id: str,
        linked_test_case: str,
        test_suite: str
    ) -> Optional[Bug]:
        """
        Fetch detailed information about a bug.

        Args:
            bug_id: The Bug ID
            linked_test_case: The linked test case name/ID
            test_suite: The test suite name

        Returns:
            Bug object or None if fetch fails
        """
        try:
            work_item = self.test_case_service.get_work_item(int(bug_id))
            fields = work_item.get("fields", {})

            # Generate the bug URL
            bug_url = f"{self._base_url}/_workitems/edit/{bug_id}"

            return Bug(
                id=bug_id,
                title=fields.get("System.Title", "Unknown"),
                state=fields.get("System.State", "Unknown"),
                severity=fields.get("Microsoft.VSTS.Common.Severity", "Unknown"),
                assigned_to=self._get_assigned_to(fields),
                linked_test_case=linked_test_case,
                test_suite=test_suite,
                url=bug_url
            )
        except Exception:
            return None

    def _get_assigned_to(self, fields: Dict[str, Any]) -> str:
        """Extract assigned to field from work item fields."""
        assigned_to = fields.get("System.AssignedTo")
        if assigned_to:
            return assigned_to.get("displayName", "Unassigned")
        return "Unassigned"
