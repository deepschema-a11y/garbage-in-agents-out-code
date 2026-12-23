"""path_trust.py - the trust of a dependency path is its weakest member."""
ORDER = {"unverified": 0, "usable": 1, "verified": 2}

def path_trust(levels):
    return min(levels, key=ORDER.__getitem__) if levels else "unverified"
