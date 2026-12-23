"""tags.py - cloud resources missing required tags or using odd values.

resources.csv: id,owner,application,environment
"""
import csv
import sys

REQUIRED = ("owner", "application", "environment")
ENVS = {"production", "test", "development"}

def problems(rows):
    out = []
    for r in rows:
        missing = [t for t in REQUIRED if not r[t].strip()]
        if missing:
            out.append((r["id"], "missing " + ", ".join(missing)))
        elif r["environment"].strip().lower() not in ENVS:
            out.append((r["id"], f"environment '{r['environment']}'"))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for i, p in problems(csv.DictReader(f)):
            print(i, p)
