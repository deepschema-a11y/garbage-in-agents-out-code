"""survivor.py - suggests which duplicate to keep, with reasons."""
def survivor(records):
    """records: dicts with sys_id, discovered (bool), relations, tasks, updated."""
    def key(r):
        return (r["discovered"], r["relations"], r["tasks"], r["updated"])
    return max(records, key=key)["sys_id"]
