"""evaluate.py - compares agent answers with known truth.

cases.csv: id,expected,answer,trust
"""
import csv
import sys
from collections import defaultdict

def results(rows):
    out = defaultdict(lambda: [0, 0])
    for r in rows:
        out[r["trust"]][0] += r["expected"].lower() == r["answer"].lower()
        out[r["trust"]][1] += 1
    return dict(out)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for level, (ok, n) in results(list(csv.DictReader(f))).items():
            print(f"{level:<11}{ok}/{n} correct")
