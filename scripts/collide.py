"""collide.py - names used by both estates for different serial numbers."""
def collisions(a, b):
    """a, b: {name: serial}"""
    return sorted(n for n in a.keys() & b.keys() if a[n] != b[n])

if __name__ == "__main__":
    print(collisions({"sql01": "A1", "web01": "A2"}, {"sql01": "B9", "web01": "A2"}))
