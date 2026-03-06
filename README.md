# 📊 Automated Daily Bug Report Generator for Azure DevOps Test Plans

This project automatically generates **daily bug reports from Azure DevOps Test Plans**.

The pipeline runs **once per day** and identifies **Test Plans whose End Date equals today's date**. It then analyzes all executed test cases inside those plans, extracts **linked bugs**, and generates a **structured bug report artifact**.

This enables QA teams and stakeholders to **automatically receive release-quality summaries without manual reporting**.

---

## 🚀 What the System Does

Every day the pipeline:

1️⃣ Fetches **all Test Plans** from Azure DevOps
2️⃣ Filters Test Plans where:

```
EndDate == Today
```

3️⃣ For each matching Test Plan:

- Fetch all **Test Suites**
- Fetch all **Test Cases** inside each suite
- Inspect **relations of every Test Case**
- Extract **Linked Bug work items**

4️⃣ Generate a **Bug Report for that specific Test Plan**

5️⃣ Upload the report as a **Pipeline Artifact**

---

## 📂 Project Structure

```
/ Automated-BugReport
├── main.py                     # Main entry point
├── config.py                   # Configuration settings
├── azure_client.py             # Azure DevOps API client
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── services/                   # Azure DevOps service layer
│   ├── __init__.py
│   ├── test_plan_service.py    # Test Plan operations
│   ├── test_suite_service.py   # Test Suite operations
│   └── test_case_service.py    # Test Case operations
├── extractors/                 # Data extraction layer
│   ├── __init__.py
│   └── bug_extractor.py        # Bug extraction logic
└── generators/                 # Report generation layer
    ├── __init__.py
    └── report_generator.py     # HTML, CSV, JSON reports
```

---

## 🛠 Tech Stack

- **Python 3.11**
- **Azure DevOps REST API**
- **requests** library

---

## ⚙️ Configuration

Set the following environment variables:

| Variable | Description |
|----------|-------------|
| `ADO_ORG` | Azure DevOps Organization name |
| `ADO_PROJECT` | Azure DevOps Project name |
| `ADO_PAT` | Personal Access Token with appropriate permissions |

---

## 🚦 Usage

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set environment variables:
```bash
export ADO_ORG="your-org"
export ADO_PROJECT="your-project"
export ADO_PAT="your-pat-token"
```

3. Run the generator:
```bash
python main.py
```

---

## 📝 Report Formats

Reports are generated in three formats:

- **HTML** - Styled web report with table layout
- **CSV** - Comma-separated values for data analysis
- **JSON** - Structured data for programmatic use

Reports are saved to the `reports/` directory.

---

## 🔄 Automation Flow

```
Pipeline Trigger (Daily)
      ↓
Fetch Test Plans
      ↓
Filter by End Date = Today
      ↓
For Each Test Plan
    ↓
Fetch Suites
    ↓
Fetch Test Cases
    ↓
Check Relations
    ↓
Extract Bugs
      ↓
Generate Report
      ↓
Upload Artifact
```

---

## 🎯 Benefits

✔ Automatic release bug summaries  
✔ No manual QA reporting needed  
✔ Visibility for stakeholders  
✔ Easy historical tracking of defects per release  
✔ Supports multiple Test Plans in a single run  

---

## 💡 Future Enhancements

- Generate **trend analytics** of bugs per release
- Send report automatically to **Teams / Slack / Email**
- Add **severity-based charts**
- Track **reopened bugs**
- Include **test run results (Passed / Failed)**
