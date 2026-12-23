"""undo.py - builds a reversal plan from an action log, newest first."""
def reversal(log, actor, since):
    """log: dicts with actor, time, record, field, old, new."""
    mine = [e for e in log if e["actor"] == actor and e["time"] >= since]
    return [(e["record"], e["field"], e["old"], e["new"])
            for e in sorted(mine, key=lambda e: e["time"], reverse=True)]

def safe_to_revert(current, expected_new):
    return current == expected_new

if __name__ == "__main__":
    log = [{"actor": "agent1", "time": 2, "record": "ci1", "field": "group",
            "old": "A", "new": "B"}]
    print(reversal(log, "agent1", 1), safe_to_revert("C", "B"))
