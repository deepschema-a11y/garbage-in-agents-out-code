"""expiry.py - certificates expiring soon, with those lacking an owner first.

certs.csv: name,expires,owner,service
"""
import csv
import sys
from datetime import date

def due(rows, today, days=60):
    near = [r for r in rows
            if (date.fromisoformat(r["expires"]) - today).days <= days]
    return sorted(near, key=lambda r: (bool(r["owner"]), r["expires"]))

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for r in due(csv.DictReader(f), date.today()):
            print(r["expires"], r["name"], r["owner"] or "NO OWNER", r["service"])
