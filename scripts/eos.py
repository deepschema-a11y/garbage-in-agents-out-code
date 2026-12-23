"""eos.py - hosts past or near end of support, from a small date table.

The dates here are examples. Load the vendor's published dates.
"""
from datetime import date

SUPPORT = {"exampleos 1": date(2025, 6, 30), "exampleos 2": date(2027, 4, 30),
           "exampleos 3": date(2030, 1, 31)}

def status(os_name, today, warn_days=365):
    end = SUPPORT.get(os_name.strip().lower())
    if end is None:
        return "unknown"
    if end < today:
        return "unsupported"
    return "ending" if (end - today).days <= warn_days else "supported"

if __name__ == "__main__":
    for name in ["ExampleOS 1", "ExampleOS 2", "ExampleOS 3", "Mystery 9"]:
        print(name, status(name, date(2026, 12, 1)))
