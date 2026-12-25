CREATE TABLE students (
    student_id TEXT PRIMARY KEY,
    centre TEXT NOT NULL,
    course TEXT NOT NULL,
    enrollment_month TEXT NOT NULL,
    fee_due INTEGER NOT NULL CHECK (fee_due > 0),
    fee_paid INTEGER NOT NULL CHECK (fee_paid BETWEEN 0 AND fee_due),
    classes_scheduled INTEGER NOT NULL CHECK (classes_scheduled > 0),
    classes_attended INTEGER NOT NULL CHECK (classes_attended BETWEEN 0 AND classes_scheduled)
);
CREATE VIEW student_metrics AS
SELECT *,
       fee_due - fee_paid AS outstanding,
       ROUND(100.0 * classes_attended / classes_scheduled, 2) AS attendance_pct,
       CASE WHEN fee_paid = fee_due THEN 'Paid'
            WHEN fee_paid = 0 THEN 'Unpaid'
            ELSE 'Partial' END AS payment_status
FROM students;
