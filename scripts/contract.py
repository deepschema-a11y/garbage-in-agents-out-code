"""contract.py - checks a tool's query against its allowed contract."""
CONTRACT = {"tables": {"cmdb_ci_server", "cmdb_rel_ci"},
            "fields": {"name", "environment", "support_group", "parent", "child"},
            "max_rows": 200}

def violations(query):
    out = []
    if query["table"] not in CONTRACT["tables"]:
        out.append("table")
    extra = set(query["fields"]) - CONTRACT["fields"]
    if extra:
        out.append(f"fields {sorted(extra)}")
    if query.get("limit", 10 ** 9) > CONTRACT["max_rows"]:
        out.append("row limit")
    return out
