"""usable_history.py - filters past incidents to ones fit to learn from."""
JUNK_CI = {"", "unknown", "generic server", "other"}

def usable(incidents):
    return [i for i in incidents
            if i["ci"].strip().lower() not in JUNK_CI
            and i["close_code"] != "duplicate"
            and i["reassignments"] <= 2]

if __name__ == "__main__":
    print(len(usable([{"ci": "Unknown", "close_code": "solved", "reassignments": 0},
                      {"ci": "app-01", "close_code": "solved", "reassignments": 1}])))
