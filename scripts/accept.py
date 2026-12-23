"""accept.py - acceptance check for a delivered batch of services."""
def rejected(services):
    """services: {name: {check: bool}}"""
    return {n: [k for k, ok in c.items() if not ok]
            for n, c in services.items() if not all(c.values())}

if __name__ == "__main__":
    print(rejected({"claims": {"owner": True, "deps_verified": True},
                    "payroll": {"owner": True, "deps_verified": False}}))
