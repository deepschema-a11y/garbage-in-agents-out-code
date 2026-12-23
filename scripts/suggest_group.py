"""suggest_group.py - likely support group from who resolved past incidents.

resolved.csv: ci,group
"""
import csv
import sys
from collections import Counter, defaultdict

def suggest(rows, min_count=5, min_share=0.6):
    by = defaultdict(Counter)
    for r in rows:
        by[r["ci"]][r["group"]] += 1
    out = {}
    for ci, groups in by.items():
        group, n = groups.most_common(1)[0]
        total = sum(groups.values())
        if total >= min_count and n / total >= min_share:
            out[ci] = (group, round(n / total, 2))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for ci, (group, share) in sorted(suggest(csv.DictReader(f)).items()):
            print(f"{ci}: {group} ({share})")
