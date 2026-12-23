"""allowed.py - a gate in code, independent of what the model says."""
ALLOWED = {"suggester": {("incident", "read"), ("cmdb_ci", "read"),
                         ("suggestion", "create")}}

def check(agent, table, operation):
    return (table, operation) in ALLOWED.get(agent, set())

if __name__ == "__main__":
    print(check("suggester", "incident", "update"))
