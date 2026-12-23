"""outcomes.py - agent actions later reversed or reassigned, by trust level."""
from collections import Counter

def reversal_rate(actions):
    """actions: dicts with trust and reversed (bool)."""
    total, bad = Counter(), Counter()
    for a in actions:
        total[a["trust"]] += 1
        bad[a["trust"]] += a["reversed"]
    return {k: round(bad[k] / total[k], 3) for k in total}
