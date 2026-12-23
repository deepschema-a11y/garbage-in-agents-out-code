"""release.py - refuse a release that lacks evidence."""
ITEMS = ["limits", "contracts", "readiness", "test_results",
         "injection_test", "reversal", "owner"]

def missing(evidence):
    return [i for i in ITEMS if not evidence.get(i)]

if __name__ == "__main__":
    print(missing({"limits": "doc-1", "owner": "ana"}))
