"""themes.py - counts interview notes by theme.

notes.csv: person,theme
"""
import csv
import sys
from collections import Counter

def themes(rows):
    people = {(r["theme"], r["person"]) for r in rows}
    return Counter(t for t, _ in people).most_common()

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for theme, n in themes(csv.DictReader(f)):
            print(f"{n}  {theme}")
