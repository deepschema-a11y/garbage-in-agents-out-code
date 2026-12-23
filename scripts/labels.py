"""labels.py - workloads without the labels that tie them to a service."""
import json
import sys

NEEDED = ("app.kubernetes.io/name", "owner")

def unlabelled(doc):
    out = []
    for item in doc.get("items", []):
        labels = item["metadata"].get("labels", {})
        missing = [k for k in NEEDED if k not in labels]
        if missing:
            out.append((item["metadata"]["namespace"], item["metadata"]["name"], missing))
    return out

if __name__ == "__main__":
    for row in unlabelled(json.load(open(sys.argv[1]))):
        print(row)
