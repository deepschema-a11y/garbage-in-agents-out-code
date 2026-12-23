"""make_sample_data.py - writes invented CSV files for trying the scripts."""
import csv

FILES = {
    "cis.csv": [["name", "serial", "owner", "environment", "last_seen", "relations"],
                ["app-01", "S1", "ana", "Production", "2026-12-01", "3"],
                ["app-02", "S1", "", "", "2026-01-05", "0"]],
    "services.csv": [["service", "owner", "support_group", "environment_known",
                      "deps_verified", "duplicates"],
                     ["Claims", "ana", "claims-ops", "yes", "yes", "0"],
                     ["Payroll", "", "fin-it", "yes", "no", "2"]],
    "a.csv": [["key", "attribute", "value"], ["app-01", "environment", "Production"]],
    "b.csv": [["key", "attribute", "value"], ["app-01", "environment", "Test"]],
    "resolved.csv": [["ci", "group"]] + [["app-01", "claims-ops"]] * 6,
    "cases.csv": [["id", "expected", "answer", "trust"],
                  ["1", "claims-ops", "claims-ops", "verified"],
                  ["2", "fin-it", "desktop", "unverified"]],
}

if __name__ == "__main__":
    for name, rows in FILES.items():
        with open(name, "w", newline="") as f:
            csv.writer(f).writerows(rows)
        print("wrote", name)
