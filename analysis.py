"""Load CSV into SQLite, run the SQL report, and save reproducible results."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
def connect():
    db = sqlite3.connect(':memory:')
    db.row_factory = sqlite3.Row
    db.executescript((ROOT / 'sql/schema.sql').read_text())
    with (ROOT / 'data/students.csv').open() as f:
        rows = list(csv.DictReader(f))
    db.executemany('INSERT INTO students VALUES (:student_id,:centre,:course,:enrollment_month,:fee_due,:fee_paid,:classes_scheduled,:classes_attended)', rows)
    return db

def main():
    db = connect()
    blocks = []
    for query in (ROOT / 'sql/analysis.sql').read_text().split(';'):
        if not query.strip():
            continue
        cursor = db.execute(query)
        rows = cursor.fetchall()
        headings = [col[0] for col in cursor.description]
        label = query.strip().splitlines()[0].lstrip('- ')
        blocks.append(label + '\n' + ' | '.join(headings) + '\n' +
                      ('\n'.join(' | '.join(map(str, row)) for row in rows) or '(no rows)'))
    result = '\n\n'.join(blocks)
    (ROOT / 'data/sql_results.txt').write_text(result + '\n')
    print(result)
    db.close()

if __name__ == '__main__':
    main()
