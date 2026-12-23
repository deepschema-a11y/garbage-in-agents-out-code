"""payloads.py - builds engine payloads from a CSV, skipping unidentifiable rows.

servers.csv: name,serial_number,ip_address
"""
import csv
import json
import sys

def payload(rows, cls="cmdb_ci_linux_server"):
    items, skipped = [], []
    for r in rows:
        if not r.get("serial_number") and not r.get("name"):
            skipped.append(r)
            continue
        items.append({"className": cls,
                      "values": {k: v.strip() for k, v in r.items() if v.strip()}})
    return {"items": items}, skipped

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        data, skipped = payload(csv.DictReader(f))
    print(json.dumps(data, indent=2))
    print(f"skipped {len(skipped)} rows", file=sys.stderr)
