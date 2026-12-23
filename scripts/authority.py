"""authority.py - compares two source exports and lists disagreements.

a.csv, b.csv: key,attribute,value
"""
import csv
import sys

def load(path):
    with open(path, newline="") as f:
        return {(r["key"], r["attribute"]): r["value"].strip().lower()
                for r in csv.DictReader(f)}

def disagreements(a, b):
    return sorted((k, a[k], b[k]) for k in a.keys() & b.keys() if a[k] != b[k])

if __name__ == "__main__":
    for (key, attr), va, vb in disagreements(load(sys.argv[1]), load(sys.argv[2])):
        print(f"{key} {attr}: {va} | {vb}")
