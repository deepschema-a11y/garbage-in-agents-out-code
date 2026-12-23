"""thanks.py - who reported the most confirmed data faults this month."""
from collections import Counter

def top_reporters(findings, n=5):
    return Counter(f["reporter"] for f in findings if f["confirmed"]).most_common(n)
