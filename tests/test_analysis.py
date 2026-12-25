import unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from analysis import connect

class TestMIS(unittest.TestCase):
    def setUp(self): self.db = connect()
    def tearDown(self): self.db.close()
    def test_count_and_unique(self):
        self.assertEqual(tuple(self.db.execute('SELECT COUNT(*), COUNT(DISTINCT student_id) FROM students').fetchone()), (240,240))
    def test_fee_reconciliation(self):
        due, paid, outstanding = self.db.execute('SELECT SUM(fee_due),SUM(fee_paid),SUM(outstanding) FROM student_metrics').fetchone()
        self.assertEqual(due, paid + outstanding)
    def test_no_invalid_attendance(self):
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM student_metrics WHERE attendance_pct NOT BETWEEN 0 AND 100').fetchone()[0],0)
    def test_status(self):
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM student_metrics WHERE (payment_status='Paid') != (outstanding=0)").fetchone()[0],0)
if __name__ == '__main__': unittest.main()
