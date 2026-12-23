"""context.py - dependencies within a few hops, weakest trust first noted."""
from collections import deque

def neighbourhood(graph, start, hops=2, cap=50):
    seen, queue, out = {start}, deque([(start, 0)]), []
    while queue and len(out) < cap:
        node, depth = queue.popleft()
        if depth == hops:
            continue
        for nxt in graph.get(node, []):
            if nxt not in seen and len(out) < cap:
                seen.add(nxt)
                out.append((nxt, depth + 1))
                queue.append((nxt, depth + 1))
    return out

if __name__ == "__main__":
    print(neighbourhood({"a": ["b", "c"], "b": ["d"], "d": ["e"]}, "a"))
