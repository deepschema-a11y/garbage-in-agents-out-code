"""first_action.py - scores candidate actions. All scores are 1 to 5."""
def score(a):
    return a["value"] * a["frequency"] * a["reversible"] / (a["data_needed"] * a["harm"])

if __name__ == "__main__":
    options = {
        "suggest_group": dict(value=3, frequency=5, reversible=5, data_needed=2, harm=1),
        "restart_prod": dict(value=4, frequency=2, reversible=2, data_needed=5, harm=5),
    }
    for name, a in sorted(options.items(), key=lambda kv: -score(kv[1])):
        print(f"{name:<14}{score(a):.1f}")
