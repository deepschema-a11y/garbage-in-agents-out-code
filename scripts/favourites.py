"""favourites.py - values chosen far more often than chance would suggest."""
from collections import Counter

def suspicious(values, share=0.4, min_rows=50):
    filled = [v for v in values if v]
    if len(filled) < min_rows:
        return []
    return [(v, round(n / len(filled), 2))
            for v, n in Counter(filled).most_common(3) if n / len(filled) >= share]

if __name__ == "__main__":
    print(suspicious(["Service Desk"] * 70 + ["Claims Ops"] * 30))
