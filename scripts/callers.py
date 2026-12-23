"""callers.py - integration users calling CMDB APIs that are not registered.

api.csv: user,path      registered.csv: user
"""
import csv
import sys

def unregistered(calls, registered):
    ok = {r["user"] for r in registered}
    return sorted({c["user"] for c in calls
                   if "cmdb" in c["path"].lower() and c["user"] not in ok})

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as a, open(sys.argv[2], newline="") as b:
        print("\n".join(unregistered(csv.DictReader(a), list(csv.DictReader(b)))))
