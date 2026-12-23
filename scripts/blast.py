"""blast.py - other actions that relied on the same bad record."""
def affected(actions, bad_ci):
    """actions: dicts with id and cis (list)."""
    return [a["id"] for a in actions if bad_ci in a["cis"]]

if __name__ == "__main__":
    print(affected([{"id": 1, "cis": ["db1"]}, {"id": 2, "cis": ["web1"]},
                    {"id": 3, "cis": ["web1", "db1"]}], "db1"))
