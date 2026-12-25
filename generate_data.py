"""Generate reproducible synthetic enrollment records; no personal information."""
import csv
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
rng = random.Random(42)
rows = []
centres = ['Delhi', 'Noida', 'Gurugram', 'Ghaziabad']
courses = {'JEE': 28000, 'NEET': 32000, 'Foundation': 16000}
for i in range(1, 241):
    centre = rng.choice(centres)
    course = rng.choice(list(courses))
    month = rng.choice(['2026-07', '2026-08', '2026-09', '2026-10', '2026-11', '2026-12'])
    due = courses[course]
    paid = rng.choices([due, due // 2, 0], [65, 25, 10])[0]
    scheduled = rng.randint(18, 25)
    attendance = rng.randint(9 if centre == 'Ghaziabad' else 12, scheduled)
    rows.append(dict(student_id=f'S{i:04d}', centre=centre, course=course,
                     enrollment_month=month, fee_due=due, fee_paid=paid,
                     classes_scheduled=scheduled, classes_attended=attendance))
with (ROOT / 'data/students.csv').open('w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
(ROOT / 'data/students.js').write_text('window.STUDENTS = ' + json.dumps(rows, separators=(',', ':')) + ';\n')
print(f'Generated {len(rows)} synthetic records.')
