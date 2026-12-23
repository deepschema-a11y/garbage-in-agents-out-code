"""locations.py - location names that differ only in form."""
import re
from collections import defaultdict

def clusters(names):
    found = defaultdict(list)
    for n in names:
        key = re.sub(r"[^a-z0-9]", "", n.lower().replace("street", "st"))
        found[key].append(n)
    return [v for v in found.values() if len(v) > 1]

if __name__ == "__main__":
    print(clusters(["12 High Street", "12 High St.", "Leeds DC", "Leeds-DC"]))
