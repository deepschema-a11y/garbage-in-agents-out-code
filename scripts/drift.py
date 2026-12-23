"""drift.py - where a team's sheet and the CMDB disagree, field by field."""
import csv
import sys
from collections import Counter

def drift(sheet, cmdb, fields):
    """sheet, cmdb: {name: row dict}"""
    count = Counter()
    for name in sheet.keys() & cmdb.keys():
        for f in fields:
            if sheet[name].get(f, "").lower() != cmdb[name].get(f, "").lower():
                count[f] += 1
    return {"only_sheet": sorted(sheet.keys() - cmdb.keys()),
            "differences": dict(count)}

if __name__ == "__main__":
    load = lambda p: {r["name"]: r for r in csv.DictReader(open(p, newline=""))}
    print(drift(load(sys.argv[1]), load(sys.argv[2]), ["owner", "environment"]))
