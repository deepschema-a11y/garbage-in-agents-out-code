"""exempt.py - keep known special cases out of cleanup lists, with a reason."""
def filtered(candidates, exempt):
    """exempt: {name: reason}. Every exemption must give a reason."""
    bad = [n for n, why in exempt.items() if not why.strip()]
    if bad:
        raise ValueError(f"exemptions without reason: {bad}")
    return [c for c in candidates if c not in exempt]

if __name__ == "__main__":
    print(filtered(["dr-db1", "old-web"], {"dr-db1": "standby for claims database"}))
