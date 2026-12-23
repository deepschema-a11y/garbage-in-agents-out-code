"""queue.py - open findings by cause and age."""
from collections import defaultdict
from datetime import date

def summary(findings, today):
    out = defaultdict(lambda: [0, 0])
    for f in findings:
        if f["closed"]:
            continue
        out[f["cause"]][0] += 1
        out[f["cause"]][1] = max(out[f["cause"]][1], (today - f["opened"]).days)
    return sorted(out.items(), key=lambda kv: -kv[1][0])

if __name__ == "__main__":
    print(summary([{"cause": "import", "opened": date(2026, 11, 1), "closed": False},
                   {"cause": "manual", "opened": date(2026, 12, 1), "closed": False}],
                  date(2026, 12, 20)))
