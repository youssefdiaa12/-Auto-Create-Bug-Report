"""
Main entry point for Automated Daily Bug Report Generator.

This script:
1. Fetches Test Plans from Azure DevOps
2. Filters Test Plans where EndDate == Today
3. For each matching Test Plan:
   - Fetches all Test Suites (including nested suites)
   - Fetches all Test Cases in each suite
   - Extracts linked Bug work items
4. Generates bug reports (HTML, CSV, JSON)
"""

import datetime
import os
import sys

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import Config
from azure_client import AzureDevOpsClient
from services import TestPlanService, TestSuiteService, TestCaseService
from extractors import BugExtractor
from generators import ReportGenerator


class BugReportGenerator:
    """Orchestrates the bug report generation process."""

    def __init__(self):
        """Initialize the bug report generator with all required services."""
        self.config = Config()
        self.client = AzureDevOpsClient(self.config)
        
        # Initialize services
        self.test_plan_service = TestPlanService(self.client)
        self.test_suite_service = TestSuiteService(self.client)
        self.test_case_service = TestCaseService(self.client)
        
        # Initialize extractor and generator
        self.bug_extractor = BugExtractor(
            self.test_case_service,
            self.config.org,
            self.config.project
        )
        self.report_generator = ReportGenerator(self.config.reports_dir)
        
        # Get today's date
        self.today = datetime.date.today().isoformat()

    def run(self):
        """Execute the bug report generation process."""
        print(f"=== Bug Report Generator - {self.today} ===\n")

        # Fetch test plans ending today
        plans = self.test_plan_service.get_by_end_date(self.today)
        
        if not plans:
            print("No Test Plans found ending today.")
            return

        print(f"Found {len(plans)} Test Plan(s) ending today.\n")

        # Process each test plan
        for plan in plans:
            self._process_test_plan(plan)

    def _process_test_plan(self, plan: dict):
        """Process a single Test Plan and generate its bug report."""
        plan_id = plan["id"]
        plan_name = plan["name"]

        print(f"Processing: {plan_name} (ID: {plan_id})")

        # Get all test suites (API returns them in a flat list)
        suites = self.test_suite_service.get_by_plan(plan_id)
        print(f"  Found {len(suites)} test suite(s)")
        
        # Extract bugs from all test cases in all suites
        all_bugs = []
        
        for suite in suites:
            suite_id = suite["id"]
            suite_name = suite.get("name", f"Suite {suite_id}")
            suite_type = suite.get("suiteType", "unknown")
            
            # Determine suite path for better tracking
            parent_info = ""
            if suite.get("parentSuite"):
                parent_info = f" (child of: {suite['parentSuite'].get('name', 'unknown')})"
            
            # Get test cases in this suite
            test_cases = self.test_case_service.get_by_suite(plan_id, suite_id)
            
            if test_cases:
                print(f"  Processing: {suite_name}{parent_info} - {len(test_cases)} test case(s)")

            for tc in test_cases:
                # Use helper methods to extract test case info from API response
                tc_id = self.test_case_service.get_test_case_id(tc)
                tc_name = self.test_case_service.get_test_case_name(tc)

                if not tc_id:
                    continue

                # Extract bugs from this test case
                bugs = self.bug_extractor.extract_from_test_case(
                    tc_id,
                    tc_name,
                    suite_name
                )
                all_bugs.extend(bugs)

        # Remove duplicates by bug ID
        unique_bugs = self._deduplicate_bugs(all_bugs)

        print(f"  Found {len(unique_bugs)} unique bug(s)")

        # Generate reports
        if unique_bugs:
            files = self.report_generator.generate_all(plan_name, unique_bugs)
            for fmt, path in files.items():
                print(f"  Generated {fmt.upper()}: {path}")
        else:
            print("  No bugs found - skipping report generation")

        print()

    @staticmethod
    def _deduplicate_bugs(bugs: list) -> list:
        """Remove duplicate bugs based on ID."""
        seen = set()
        unique = []
        
        for bug in bugs:
            if bug.id not in seen:
                seen.add(bug.id)
                unique.append(bug)
        
        return unique


def main():
    """Main entry point."""
    try:
        generator = BugReportGenerator()
        generator.run()
    except ValueError as e:
        print(f"Configuration Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        raise


if __name__ == "__main__":
    main()
