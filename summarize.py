"""Check descriptive statistics from the supplied offline results."""
import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean
from math import isclose

base = Path(__file__).resolve().parent / "results"
groups = defaultdict(list)
with (base / "coverage_sensitivity_records.csv").open(newline="") as f:
    for row in csv.DictReader(f):
        groups[(row["shape"], float(row["nominal"]))].append(
            (float(row["coverage"]), float(row["area"]))
        )
with (base / "coverage_sensitivity_summary.csv").open(newline="") as f:
    expected = {(r["shape"], float(r["nominal"])): (float(r["coverage"]), float(r["area"])) for r in csv.DictReader(f)}
assert groups.keys() == expected.keys()
for key, rows in sorted(groups.items()):
    assert len(rows) == 216
    actual = tuple(mean(values) for values in zip(*rows))
    assert all(isclose(x, y, rel_tol=1e-10, abs_tol=1e-10) for x, y in zip(actual, expected[key]))
    print(key, len(rows), *actual)
print("All 12 summary groups verified.")
