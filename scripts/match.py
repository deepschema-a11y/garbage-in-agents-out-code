"""match.py - match scanner findings to CIs by name, then address, strictly."""
def match(finding, cis):
    """cis: dicts with id, name, ip. Returns id, or None if absent or ambiguous."""
    name = finding.get("host", "").split(".")[0].lower()
    by_name = [c for c in cis if c["name"].lower() == name]
    if len(by_name) == 1:
        return by_name[0]["id"]
    by_ip = [c for c in (by_name or cis) if c["ip"] == finding.get("ip")]
    return by_ip[0]["id"] if len(by_ip) == 1 else None

if __name__ == "__main__":
    cis = [{"id": 1, "name": "web1", "ip": "10.0.0.1"},
           {"id": 2, "name": "web1", "ip": "10.0.0.2"}]
    print(match({"host": "web1.example", "ip": "10.0.0.2"}, cis))
