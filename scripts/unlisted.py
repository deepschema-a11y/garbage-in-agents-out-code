"""unlisted.py - applications seen in sign-on data but not in the portfolio."""
import csv
import re
import sys

def norm(n):
    return re.sub(r"[^a-z0-9]", "", n.lower())

def unlisted(sso, portfolio):
    known = {norm(p) for p in portfolio}
    return sorted({s for s in sso if norm(s) not in known})

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as a, open(sys.argv[2], newline="") as b:
        print("\n".join(unlisted([r["name"] for r in csv.DictReader(a)],
                                 [r["name"] for r in csv.DictReader(b)])))
