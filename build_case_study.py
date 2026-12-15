"""Regenerate the fictional cohort and report using the Python standard library."""
from pathlib import Path
import csv
import random
import sqlite3

ROOT = Path(__file__).resolve().parent
plans = {"Operations": (96, 22, 3), "Customer Support": (78, 19, 2),
         "Sales": (72, 11, 2), "Finance": (54, 7, 1), "People": (16, 3, 1)}
rng = random.Random(4713)
rows = []
for dept, (count, exits, unknown) in plans.items():
    flags = [1] * exits + [0] * (count - exits - unknown) + [None] * unknown
    rng.shuffle(flags)
    for flag in flags:
        rows.append((len(rows) + 1, dept, flag))
rows += [(len(rows) + i, None, flag) for i, flag in enumerate([1, 0, 0, None], start=1)]
db = sqlite3.connect(":memory:")
db.executescript((ROOT / "case_study_schema.sql").read_text())
db.executemany("INSERT INTO cohort VALUES (?, ?, ?)", rows)
cursor = db.execute((ROOT / "case_study.sql").read_text())
report = cursor.fetchall()
assert len(rows) == len({row[0] for row in rows}) == 320
assert sum(row[1] is None for row in rows) == 4
assert sum(row[1] is not None and row[2] is None for row in rows) == 9
assert len(report) == 4 and sum(row[1] for row in report) == 292
assert report[0] == ("Customer Support", 76, 19, 25.0)
assert report[1] == ("Operations", 93, 22, 23.7)
assert not any(r[0] == "People" for r in report)

def write_csv(name, columns, values):
    with (ROOT / name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(columns)
        writer.writerows(values)

write_csv("fictional_cohort.csv", ["employee_id", "opening_department", "departed_in_quarter"], rows)
write_csv("department_results.csv", [col[0] for col in cursor.description], report)
print(*report, sep="\n")
