"""coverage.py - hosts known to other tools that discovery has not seen.

Each CSV has a column named host.
"""
import csv
import sys

def hosts(path):
    with open(path, newline="") as f:
        return {r["host"].split(".")[0].strip().lower() for r in csv.DictReader(f)
                if r["host"].strip()}

if __name__ == "__main__":
    discovery = hosts(sys.argv[1])
    for other in sys.argv[2:]:
        missing = hosts(other) - discovery
        print(f"{other}: {len(missing)} not discovered")
        for h in sorted(missing)[:20]:
            print("  ", h)
