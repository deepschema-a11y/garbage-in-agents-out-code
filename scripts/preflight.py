"""preflight.py - reasons not to act, from the record and the live system."""
def blockers(record, live):
    out = []
    for key in ("environment", "state"):
        if record.get(key) and live.get(key) and record[key] != live[key]:
            out.append(f"{key}: record says {record[key]}, live says {live[key]}")
    if not live:
        out.append("live system could not be read")
    if live.get("open_change"):
        out.append("a change is in progress")
    return out

if __name__ == "__main__":
    print(blockers({"environment": "test"}, {"environment": "production"}))
