"""worksheet.py - builds a team review sheet with faults spelled out."""
import csv
import sys

def sheet(rows, team):
    out = []
    for r in rows:
        if r["support_group"] != team:
            continue
        faults = [k for k in ("owner", "environment") if not r[k]]
        out.append({"name": r["name"], "missing": " ".join(faults), "outcome": ""})
    return sorted(out, key=lambda x: (not x["missing"], x["name"]))

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        data = sheet(csv.DictReader(f), sys.argv[2])
    w = csv.DictWriter(sys.stdout, fieldnames=["name", "missing", "outcome"])
    w.writeheader()
    w.writerows(data)
