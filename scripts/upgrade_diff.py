"""upgrade_diff.py - flags counts that moved more than a tolerance."""
def moved(before, after, tolerance=0.02):
    out = {}
    for k in before.keys() | after.keys():
        a, b = before.get(k, 0), after.get(k, 0)
        if abs(b - a) > tolerance * max(a, 1):
            out[k] = (a, b)
    return out

if __name__ == "__main__":
    print(moved({"server": 4000, "dup": 120}, {"server": 4010, "dup": 190}))
