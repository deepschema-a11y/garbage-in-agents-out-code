"""order.py - a load order from declared dependencies between feeds."""
from graphlib import TopologicalSorter

FEEDS = {"users": set(), "groups": {"users"}, "hosts": {"groups"},
         "databases": {"hosts"}, "relations": {"hosts", "databases"},
         "tags": {"hosts"}}

def order(feeds):
    return list(TopologicalSorter(feeds).static_order())

if __name__ == "__main__":
    print(" > ".join(order(FEEDS)))
