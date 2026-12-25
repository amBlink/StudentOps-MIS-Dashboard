# Excel practice — StudentOps

Open `data/students.csv` in Excel. The header row is row 1; the 240 records occupy rows 2–241. Save as an Excel workbook if you want to retain formulas. These instructions use standard Excel functions.

## 1. Add calculated fields

| Column | Header | Formula in row 2 |
| --- | --- | --- |
| I | Outstanding | `=E2-F2` |
| J | Attendance % | `=IFERROR(H2/G2,0)` |
| K | Payment Status | `=IF(F2=E2,"Paid",IF(F2=0,"Unpaid","Partial"))` |
| L | Attendance Flag | `=IF(J2<75%,"Review","On Track")` |
| M | ID Quality | `=IF(COUNTIF($A$2:$A$241,A2)>1,"Duplicate","Unique")` |

Fill the formulas down to row 241. Format column J as Percentage. Check missing values in required columns before interpreting any formula results; a zero is a valid fee amount.

## 2. Create an MIS summary on a new sheet

If your original data sheet is named Students, use these formulas:

| Metric | Formula | Expected |
| --- | --- | --- |
| Enrolments | `=COUNTA(Students!A2:A241)` | 240 |
| Fees collected | `=SUM(Students!F2:F241)` | 4,398,000 |
| Outstanding | `=SUM(Students!I2:I241)` | 1,718,000 |
| Collection rate | `=SUM(Students!F2:F241)/SUM(Students!E2:E241)` | 71.91% |
| Weighted attendance | `=SUM(Students!H2:H241)/SUM(Students!G2:G241)` | 74.32% |
| NEET pending fees | `=SUMIF(Students!C2:C241,"NEET",Students!I2:I241)` | 832,000 |
| Ghaziabad enrolments | `=COUNTIF(Students!B2:B241,"Ghaziabad")` | 73 |
| Missing student IDs | `=COUNTBLANK(Students!A2:A241)` | 0 |
| Lookup centre of S0001 | `=VLOOKUP("S0001",Students!A2:H241,2,FALSE)` | See CSV |

Format rates as percentages. Replace the sheet name if Excel uses a different name.

## 3. Pivot table

Select A1:M241 on the Students sheet → Insert → PivotTable → New Worksheet.
- Rows: centre
- Values: Count of student_id, Sum of fee_due, Sum of fee_paid, Sum of Outstanding
- Filter: course
- Insert a stacked column chart for paid and outstanding fees.

For weighted centre attendance, use the ratio of total classes attended to total classes scheduled, not the unweighted average of individual percentages.

## 4. Data cleaning

- Missing records: Data → Filter → select (Blanks) in a column's filter list. Alternatively, use Home → Find & Select → Go To Special → Blanks.
- Duplicate IDs: highlight the Student ID column using conditional formatting. Review conflicting records before Data → Remove Duplicates.
- Check that fees paid do not exceed fees due and attended classes do not exceed scheduled classes.
