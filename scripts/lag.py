"""lag.py - which copies are older than the actions that use them allow."""
def too_old(copies, limits):
    """copies: {name: age_hours}; limits: {name: max_age_hours}"""
    return sorted(n for n, age in copies.items() if age > limits.get(n, 0))

if __name__ == "__main__":
    print(too_old({"search_index": 150, "warehouse": 20, "tool_cache": 2},
                  {"search_index": 24, "warehouse": 48}))
