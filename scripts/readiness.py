"""readiness.py - can each service's records support the decision?

services.csv: service,owner,support_group,environment_known,deps_verified,duplicates
"""
import csv
import sys

RULES = {"owner": lambda v: bool(v.strip()),
         "support_group": lambda v: bool(v.strip()),
         "environment_known": lambda v: v == "yes",
         "deps_verified": lambda v: v == "yes",
         "duplicates": lambda v: int(v or 0) == 0}

def failures(row):
    return [name for name, ok in RULES.items() if not ok(row[name])]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        rows = list(csv.DictReader(f))
    ready = [r for r in rows if not failures(r)]
    print(f"ready: {len(ready)} of {len(rows)}")
    for r in rows:
        if failures(r):
            print(f"  {r['service']}: {', '.join(failures(r))}")
