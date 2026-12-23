"""unbound.py - share of alerts with no CI, by monitoring source.

alerts.csv: source,ci
"""
import csv
import sys
from collections import Counter

def unbound_share(rows):
    total, none = Counter(), Counter()
    for r in rows:
        total[r["source"]] += 1
        none[r["source"]] += not r["ci"].strip()
    return {s: round(none[s] / total[s], 2) for s in total}

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for source, share in sorted(unbound_share(csv.DictReader(f)).items(),
                                    key=lambda x: -x[1]):
            print(f"{source:<16}{share:.0%}")
