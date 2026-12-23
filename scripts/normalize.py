"""normalize.py - applies a mapping table and reports unmapped values.

values.csv: manufacturer      map.csv: variant,standard
"""
import csv
import sys

def apply(values, mapping):
    table = {k.strip().lower(): v for k, v in mapping.items()}
    out, unmapped = [], set()
    for v in values:
        key = v.strip().lower()
        if key in table:
            out.append(table[key])
        else:
            out.append(v.strip())
            unmapped.add(v.strip())
    return out, sorted(unmapped)

if __name__ == "__main__":
    print(apply(["Msft", "Microsoft Corp", "Acme"],
                {"msft": "Microsoft", "microsoft corp": "Microsoft"}))
