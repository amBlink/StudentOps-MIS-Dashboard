# StudentOps — Student Operations & MIS Dashboard

An analytics dashboard for education operations teams to monitor enrolments, fee collections, attendance and follow-up priorities across four learning centres.

![Centre performance analysis](assets/centre-performance.png)

## Overview

Operations staff often maintain student, fee and attendance data in separate reports. StudentOps consolidates these metrics into one interactive MIS dashboard, helping a team identify pending payments and attendance gaps.

## Features

- Four KPIs: enrolments, fees collected, outstanding fees and weighted attendance rate.
- Centre, course, enrolment month and payment status filters.
- Centre-level fee breakdowns, monthly enrolment trends and actionable alerts.
- Student-level search, pagination and filtered CSV export.
- Reproducible SQL reporting and an Excel practice guide.

## Technology Stack

HTML, CSS, JavaScript, Python, SQLite, CSV, Excel (practice). No external dashboard dependencies.

## How to Run

1. Download or clone the repository and open `index.html` in a browser. No server or internet connection is required.
2. To reproduce the analysis, use Python 3:

   ```bash
   python generate_data.py
   python analysis.py
   ```

3. Open `data/students.csv` in Excel and follow [the Excel practice guide](EXCEL_GUIDE.md).
4. Run the SQL validation tests:

   ```bash
   python -m unittest discover -s tests -p test_analysis.py -v
   ```

Run the browser-independent dashboard tests with `node tests/test_dashboard_logic.js` (Node.js required).

The optional browser smoke test runs with Python Playwright and Chromium (set `CHROMIUM_PATH` to your installed Chromium executable if required): `python tests/test_dashboard.py`.

## Data & KPI Definitions

The 240 synthetic records represent individual students enrolled between July and December 2026. Each row has a unique ID, centre, course, enrolment month, fee due, fee paid, classes scheduled and classes attended. The dataset was generated with a fixed random seed; no names or real student records are included.

| KPI | Definition |
| --- | --- |
| Enrolments | Count of unique student IDs |
| Fees collected | Sum of fee paid |
| Outstanding fees | Sum of fee due minus fee paid |
| Collection rate | Total fees paid / total fees due |
| Attendance rate | Total classes attended / total classes scheduled |
| At-risk attendance | Individual attendance below 75% |

The enrolment trend measures intake by enrolment cohort, not daily attendance or payment transaction dates. Fee amounts are hypothetical Indian rupees.

## Key Findings (Synthetic Data)

- 240 enrolments; ₹43.98 lakh collected of ₹61.16 lakh due (71.91%).
- Outstanding fees total ₹17.18 lakh.
- Ghaziabad has the largest outstanding amount (₹5.78 lakh) and lowest attendance rate (68.00%).
- NEET has the largest outstanding balance by course (₹8.32 lakh).
- Overall weighted attendance is 74.32%.

**Recommendations:** Review the pending fee accounts in Ghaziabad, prioritise the largest balances, and flag students below 75% attendance for a supportive follow-up. Compare rates and cohort sizes before attributing a performance gap to a centre.

## Project Structure

```text
student-operations-mis/
├── index.html
├── styles.css
├── script.js
├── generate_data.py
├── generate_chart.py
├── analysis.py
├── EXCEL_GUIDE.md
├── INTERVIEW_GUIDE.md
├── data/
│   ├── students.csv
│   ├── students.js
│   └── sql_results.txt
├── sql/
│   ├── schema.sql
│   └── analysis.sql
├── assets/centre-performance.png
└── tests/
    ├── test_analysis.py
    ├── test_dashboard.py
    └── test_dashboard_logic.js
```

## Project Scope

This is a portfolio simulation, not a production student management system. It does not include authentication, live integrations or real-time reporting. The dashboard export includes the currently selected filters and student ID search. SQL results use SQLite; most analytical queries can also be run in SQL Server once the table schema is adapted.

## Skills Demonstrated

MIS reporting, KPI definition, SQL views and aggregation, data validation, operational analysis, dashboard design and business recommendations.
