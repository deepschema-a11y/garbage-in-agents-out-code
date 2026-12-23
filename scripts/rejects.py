"""rejects.py - groups rejection messages so that causes stand out.

errors.csv: source,message
"""
import csv
import re
import sys
from collections import Counter

def signature(message):
    return re.sub(r"'[^']*'|\b[0-9a-f]{32}\b|\d+", "#", message).strip()

def top(rows, n=10):
    return Counter((r["source"], signature(r["message"])) for r in rows).most_common(n)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for (source, msg), count in top(csv.DictReader(f)):
            print(f"{count:>6} {source}: {msg}")
