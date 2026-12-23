"""trail.py - which lookups would fail for a given incident."""
STEPS = ["service", "instance", "dependencies", "recent_changes",
         "support_group", "alerts"]

def broken(lookups):
    """lookups: {step: value or None}. An empty list is a result; None is not."""
    return [s for s in STEPS if lookups.get(s) is None]

if __name__ == "__main__":
    print(broken({"service": "Claims", "instance": "prod", "dependencies": None,
                  "recent_changes": [], "support_group": "Claims IT"}))
