"""
Report Generator for creating bug reports in various formats.
"""

import csv
import json
import os
from typing import Dict, List
from extractors.bug_extractor import Bug


class ReportGenerator:
    """Generates bug reports in HTML, CSV, and JSON formats."""

    def __init__(self, reports_dir: str = "reports"):
        """
        Initialize the Report Generator.

        Args:
            reports_dir: Directory to save reports
        """
        self.reports_dir = reports_dir
        os.makedirs(reports_dir, exist_ok=True)

    def generate_all(
        self,
        plan_name: str,
        bugs: List[Bug]
    ) -> Dict[str, str]:
        """
        Generate all report formats.

        Args:
            plan_name: Name of the Test Plan
            bugs: List of Bug objects

        Returns:
            Dictionary mapping format to file path
        """
        files = {}
        safe_name = self._sanitize_filename(plan_name)

        files["html"] = self.generate_html(safe_name, bugs)
        files["csv"] = self.generate_csv(safe_name, bugs)
        files["json"] = self.generate_json(safe_name, bugs)

        return files

    def generate_html(self, plan_name: str, bugs: List[Bug]) -> str:
        """
        Generate HTML bug report.

        Args:
            plan_name: Name of the Test Plan
            bugs: List of Bug objects

        Returns:
            Path to the generated HTML file
        """
        rows = ""
        for bug in bugs:
            # Create clickable link for bug URL
            bug_url = bug.url if bug.url else f"#{bug.id}"
            rows += f"""
            <tr>
                <td><a href="{bug_url}" target="_blank">{bug.id}</a></td>
                <td>{self._escape_html(bug.title)}</td>
                <td>{bug.state}</td>
                <td>{bug.severity}</td>
                <td>{self._escape_html(bug.assigned_to)}</td>
                <td>{self._escape_html(bug.linked_test_case)}</td>
                <td>{self._escape_html(bug.test_suite)}</td>
            </tr>
            """

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bug Report - {self._escape_html(plan_name)}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        h1 {{ color: #333; }}
        table {{ border-collapse: collapse; width: 100%; margin-top: 20px; }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
        th {{ background-color: #4CAF50; color: white; }}
        tr:nth-child(even) {{ background-color: #f2f2f2; }}
        a {{ color: #4CAF50; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
    </style>
</head>
<body>
    <h1>Bug Report - {self._escape_html(plan_name)}</h1>
    <p>Total Bugs: {len(bugs)}</p>
    <table>
        <tr>
            <th>Bug ID</th>
            <th>Title</th>
            <th>State</th>
            <th>Severity</th>
            <th>Assigned To</th>
            <th>Linked Test Case</th>
            <th>Test Suite</th>
        </tr>
        {rows}
    </table>
</body>
</html>
"""

        filename = os.path.join(self.reports_dir, f"Bug_Report_{plan_name}.html")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(html)

        print(f"Generated: {filename}")
        return filename

    def generate_csv(self, plan_name: str, bugs: List[Bug]) -> str:
        """
        Generate CSV bug report.

        Args:
            plan_name: Name of the Test Plan
            bugs: List of Bug objects

        Returns:
            Path to the generated CSV file
        """
        filename = os.path.join(self.reports_dir, f"Bug_Report_{plan_name}.csv")

        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Bug ID", "Title", "State", "Severity",
                "Assigned To", "Linked Test Case", "Test Suite", "Bug URL"
            ])

            for bug in bugs:
                writer.writerow([
                    bug.id,
                    bug.title,
                    bug.state,
                    bug.severity,
                    bug.assigned_to,
                    bug.linked_test_case,
                    bug.test_suite,
                    bug.url
                ])

        print(f"Generated: {filename}")
        return filename

    def generate_json(self, plan_name: str, bugs: List[Bug]) -> str:
        """
        Generate JSON bug report.

        Args:
            plan_name: Name of the Test Plan
            bugs: List of Bug objects

        Returns:
            Path to the generated JSON file
        """
        filename = os.path.join(self.reports_dir, f"Bug_Report_{plan_name}.json")

        data = {
            "plan_name": plan_name,
            "total_bugs": len(bugs),
            "bugs": [bug.to_dict() for bug in bugs]
        }

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

        print(f"Generated: {filename}")
        return filename

    @staticmethod
    def _sanitize_filename(name: str) -> str:
        """Sanitize filename by removing/replacing invalid characters."""
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            name = name.replace(char, "_")
        return name.replace(" ", "_")

    @staticmethod
    def _escape_html(text: str) -> str:
        """Escape HTML special characters."""
        return (
            text.replace("&", "&")
            .replace("<", "<")
            .replace(">", ">")
            .replace('"', "&quot;")
            .replace("'", "'")
        )
