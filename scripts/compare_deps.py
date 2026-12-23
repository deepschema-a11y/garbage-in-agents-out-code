"""compare_deps.py - recorded dependencies against observed connections.

Each CSV: source,target
"""
import csv
import sys

def edges(path):
    with open(path, newline="") as f:
        return {(r["source"].lower(), r["target"].lower()) for r in csv.DictReader(f)}

def compare(recorded, observed):
    return {"missing": sorted(observed - recorded),
            "unseen": sorted(recorded - observed),
            "agreed": len(recorded & observed)}

if __name__ == "__main__":
    result = compare(edges(sys.argv[1]), edges(sys.argv[2]))
    for k, v in result.items():
        print(k, v)
