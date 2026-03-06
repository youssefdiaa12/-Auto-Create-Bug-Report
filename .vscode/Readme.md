That’s actually a **very strong QA automation idea** 👍 — it turns your pipeline into a **daily automated QA reporting system** for Azure DevOps. Since you’re creating a **new repository**, the most important thing first is to design a **clear README** explaining the concept and architecture.

Below is a **clean professional README you can use for the new repo**.

---

# 📊 Automated Daily Bug Report Generator for Azure DevOps Test Plans

This project automatically generates **daily bug reports from Azure DevOps Test Plans**.

The pipeline runs **once per day** and identifies **Test Plans whose End Date equals today's date**. It then analyzes all executed test cases inside those plans, extracts **linked bugs**, and generates a **structured bug report artifact**.

This enables QA teams and stakeholders to **automatically receive release-quality summaries without manual reporting**.

---

# 🚀 What the System Does

Every day the pipeline:

1️⃣ Fetches **all Test Plans** from Azure DevOps
2️⃣ Filters Test Plans where:

```
EndDate == Today
```

3️⃣ For each matching Test Plan:

* Fetch all **Test Suites**
* Fetch all **Test Cases** inside each suite
* Inspect **relations of every Test Case**
* Extract **linked Bug work items**

4️⃣ Generate a **Bug Report for that specific Test Plan**

5️⃣ Upload the report as a **Pipeline Artifact**

---

# 📂 Handling Multiple Test Plans Ending the Same Day

Multiple releases may complete on the same date.

The system automatically generates **separate reports per Test Plan**.

Example:

```
Daily Run (2026-03-06)

Test Plan: Release 1.4 Regression
→ Bug_Report_Release_1.4_Regression.html

Test Plan: Payment System Sprint 18
→ Bug_Report_Payment_Sprint18.html
```

Each report contains **only bugs related to that specific Test Plan**.

---

# 🔎 Data Extraction Logic

The pipeline performs the following hierarchy traversal:

```
Test Plan
   ↓
Test Suites
   ↓
Test Cases
   ↓
Relations
   ↓
Linked Bugs
```

For each Test Case:

1. Retrieve work item details
2. Inspect **relations**
3. Identify relations of type:

```
System.LinkTypes.Related
System.LinkTypes.Hierarchy
System.LinkTypes.Dependency
```

4. Filter relations where:

```
Work Item Type = Bug
```

5. Collect bug information.

---

# 🐞 Bug Data Collected

Each report includes key bug information:

| Field            | Description                 |
| ---------------- | --------------------------- |
| Bug ID           | Azure DevOps Work Item ID   |
| Title            | Bug title                   |
| State            | Active / Resolved / Closed  |
| Severity         | Severity level              |
| Assigned To      | Bug owner                   |
| Linked Test Case | The failing test            |
| Test Suite       | Suite where the test exists |

---

# 🧾 Example Bug Report

Example output inside the artifact:

| Bug ID | Title                  | State    | Severity | Test Case         |
| ------ | ---------------------- | -------- | -------- | ----------------- |
| 4321   | Payment fails on retry | Active   | Critical | TC-Payment-Retry  |
| 4330   | UI freeze on refund    | Resolved | High     | TC-Refund-Process |

Reports can be generated in:

* **HTML**
* **CSV**
* **JSON**

Recommended default: **HTML + CSV**

---

# 🏗 Automation Flow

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

# 🛠 Tech Stack

* **Python 3.11**
* **Azure DevOps REST API**
* **WIQL**
* **Azure Pipelines YAML**
* **HTML Report Generator**
* **JSON/CSV Export**

---

# ⏰ Pipeline Trigger

Runs automatically **once per day**.

Example Azure Pipeline schedule:

```yaml
schedules:
- cron: "0 22 * * *"
  displayName: Daily Bug Report
  branches:
    include:
      - main
  always: true
```

---

# 📁 Recommended Repository Structure

```
/scripts
   main.py
   fetch_testplans.py
   fetch_testsuites.py
   fetch_testcases.py
   bug_extractor.py
   report_generator.py

/reports
   templates

/pipeline
   pipeline.yml

README.md
```

---

# 🎯 Benefits

✔ Automatic release bug summaries
✔ No manual QA reporting needed
✔ Visibility for stakeholders
✔ Easy historical tracking of defects per release
✔ Supports multiple Test Plans in a single run

---

# 💡 Future Enhancements

Possible improvements:

• Generate **trend analytics** of bugs per release
• Send report automatically to **Teams / Slack / Email**
• Add **severity-based charts**
• Track **reopened bugs**
• Include **test run results (Passed / Failed)**

---

# 🧠 Example Use Case

At the end of a sprint:

```
Test Plan: Sprint 25 Regression
End Date: March 6
```

The pipeline runs automatically and generates:

```
Bug_Report_Sprint25.html
```

Stakeholders immediately receive a **complete defect overview for the release**.

