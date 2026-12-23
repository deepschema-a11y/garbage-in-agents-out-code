"""chain_check.py - does each service reach at least one server?"""
def reaches(graph, start, kind, seen=None):
    seen = seen or set()
    if start in seen:
        return False
    seen.add(start)
    if start.startswith(kind):
        return True
    return any(reaches(graph, n, kind, seen) for n in graph.get(start, []))

if __name__ == "__main__":
    g = {"svc:claims": ["inst:prod"], "inst:prod": ["app:web", "db:claims"],
         "app:web": ["server:w1"], "db:claims": []}
    print(reaches(g, "svc:claims", "server:"), reaches(g, "db:claims", "server:"))
