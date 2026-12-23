"""similar_names.py - service names that look like duplicates."""
import re
from difflib import SequenceMatcher
from itertools import combinations

def norm(n):
    n = re.sub(r"\b(service|services|system|application|app)\b", "", n.lower())
    return re.sub(r"[^a-z0-9]", "", n)

def similar(names, threshold=0.85):
    return [(a, b) for a, b in combinations(sorted(names), 2)
            if SequenceMatcher(None, norm(a), norm(b)).ratio() >= threshold]

if __name__ == "__main__":
    print(similar(["Email", "E-mail Service", "Payroll", "Payroll System", "Claims"]))
