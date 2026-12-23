"""trend.py - change in quality counts between the last two runs.

trend.csv: date,duplicates,stale,ownerless
"""
import csv
import sys

def delta(rows):
    rows = sorted(rows, key=lambda r: r["date"])
    if len(rows) < 2:
        return {}
    a, b = rows[-2], rows[-1]
    return {k: int(b[k]) - int(a[k]) for k in b if k != "date"}

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print(delta(list(csv.DictReader(f))))
