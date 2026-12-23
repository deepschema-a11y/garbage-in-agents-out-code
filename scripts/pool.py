"""pool.py - pool members that are unknown or retired in the CMDB."""
def problems(members, cmdb):
    """members: host names. cmdb: {host: status}"""
    out = {}
    for m in members:
        status = cmdb.get(m.lower())
        if status is None:
            out[m] = "not in CMDB"
        elif status != "operational":
            out[m] = f"marked {status} but serving traffic"
    return out

if __name__ == "__main__":
    print(problems(["web1", "web2", "web9"], {"web1": "operational", "web2": "retired"}))
