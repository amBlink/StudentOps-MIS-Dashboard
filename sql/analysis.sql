-- 1. Overall MIS: weighted attendance and fee collection rates
SELECT COUNT(*) AS enrolments, SUM(fee_due) AS total_due,
       SUM(fee_paid) AS collected, SUM(outstanding) AS outstanding,
       ROUND(100.0 * SUM(fee_paid) / NULLIF(SUM(fee_due), 0), 2) AS collection_pct,
       ROUND(100.0 * SUM(classes_attended) / NULLIF(SUM(classes_scheduled), 0), 2) AS attendance_pct
FROM student_metrics;

-- 2. Centre-level report
SELECT centre, COUNT(*) AS enrolments, SUM(fee_paid) AS collected,
       SUM(outstanding) AS outstanding,
       ROUND(100.0 * SUM(classes_attended) / SUM(classes_scheduled), 2) AS attendance_pct
FROM student_metrics GROUP BY centre ORDER BY outstanding DESC;

-- 3. Monthly intake and associated fee collection by enrollment cohort
SELECT enrollment_month, COUNT(*) AS enrolments, SUM(fee_paid) AS collected
FROM student_metrics GROUP BY enrollment_month ORDER BY enrollment_month;

-- 4. Course-level fee gaps
SELECT course, SUM(outstanding) AS outstanding
FROM student_metrics GROUP BY course ORDER BY outstanding DESC;

-- 5. Students requiring attendance intervention (under 75%)
SELECT student_id, centre, course, attendance_pct
FROM student_metrics WHERE attendance_pct < 75 ORDER BY attendance_pct;

-- 6. Pending fees by centre, only centres with over 10 pending accounts
SELECT centre, COUNT(*) AS pending_accounts, SUM(outstanding) AS outstanding
FROM student_metrics WHERE outstanding > 0
GROUP BY centre HAVING COUNT(*) > 10 ORDER BY outstanding DESC;

-- 7. Duplicate IDs (expect none)
SELECT student_id, COUNT(*) AS occurrences FROM students
GROUP BY student_id HAVING COUNT(*) > 1;

-- 8. Missing key fields (expect none, checks staging data in a real pipeline)
SELECT * FROM students WHERE student_id IS NULL OR centre IS NULL OR fee_paid IS NULL;
