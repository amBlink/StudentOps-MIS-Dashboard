# Interview practice

The following notes cover the analytical decisions and limitations of this simulated MIS dashboard.

**What problem does this solve?** An education operations team needs a clear view of enrolments, fees and attendance to prioritise daily follow-ups.

**Why use a SQL view?** The view defines outstanding fees, attendance percentage and payment status once, so reporting queries use consistent business rules.

**Why weighted attendance?** Students have different numbers of scheduled classes. Dividing the total attended by the total scheduled measures the overall attendance rate without giving a student with fewer scheduled classes disproportionate weight.

**How would you build an Excel MIS?** Import the CSV, validate unique IDs and missing fields, calculate status and outstanding fees, then create a centre-level pivot table and compare its totals against SQL.

**What action would you recommend?** In the simulated dataset, Ghaziabad has the highest outstanding fees and the lowest weighted attendance. Review fee accounts and investigate attendance issues; the data alone does not prove the causes.

**How would you extend it?** Add a dated payment transaction table, attendance events, access controls, and a scheduled data refresh.

**Further improvements:** Add a centre/course cross-tab in SQL and an Excel pivot report; compare both with the dashboard totals.
