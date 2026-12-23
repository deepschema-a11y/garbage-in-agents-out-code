"""classify.py - sorts exported CI rows into kinds of fault.

cis.csv: name,serial,owner,environment,last_seen,relations
"""
import csv
import sys
from collections import Counter
from datetime import date

def faults(r, today, stale_days=60, serials=None):
    out = []
    if not r["owner"] or not r["environment"]:
        out.append("missing")
    if serials and r["serial"] and serials[r["serial"]] > 1:
        out.append("duplicate")
    if not r["last_seen"] or (today - date.fromisoformat(r["last_seen"])).days > stale_days:
        out.append("stale")
    if int(r["relations"] or 0) == 0:
        out.append("unconnected")
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        rows = list(csv.DictReader(f))
    serials = Counter(r["serial"] for r in rows)
    total = Counter(x for r in rows for x in faults(r, date.today(), serials=serials))
    print(dict(total), "of", len(rows))
