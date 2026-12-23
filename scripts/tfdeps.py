"""tfdeps.py - list resource dependencies found in a Terraform plan in JSON."""
import json
import sys

def references(plan):
    out = []
    root = plan.get("configuration", {}).get("root_module", {})
    for res in root.get("resources", []):
        for expr in res.get("expressions", {}).values():
            if isinstance(expr, dict):
                for ref in expr.get("references", []):
                    if not ref.startswith(("var.", "local.")):
                        out.append((res["address"], ref))
    return sorted(set(out))

if __name__ == "__main__":
    for pair in references(json.load(open(sys.argv[1]))):
        print(*pair, sep=" -> ")
