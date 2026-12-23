"""absent.py - records a source used to report and no longer does."""
def vanished(previous, current, min_share=0.8):
    """previous/current: sets of source keys. Refuses a suspicious drop."""
    if previous and len(current) < min_share * len(previous):
        raise RuntimeError("source returned far fewer records; check the feed")
    return sorted(previous - current)

if __name__ == "__main__":
    print(vanished({"a", "b", "c", "d", "e"}, {"a", "b", "c", "d"}))
