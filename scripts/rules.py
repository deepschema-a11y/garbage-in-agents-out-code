"""rules.py - the same required-field idea, run over an export."""
REQUIRED = {"server": ["environment", "support_group", "operational_status"],
            "instance": ["owner", "support_group", "criticality"]}

def score(rows):
    """rows: dicts with class and attributes."""
    result = {}
    for cls, fields in REQUIRED.items():
        mine = [r for r in rows if r["class"] == cls]
        if mine:
            result[cls] = round(sum(all(r.get(f) for f in fields)
                                    for r in mine) / len(mine), 2)
    return result
