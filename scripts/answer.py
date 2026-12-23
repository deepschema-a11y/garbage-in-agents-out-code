"""answer.py - builds the three part answer and flags a missing basis."""
def compose(conclusion, basis, unknown):
    if not basis:
        return "No recommendation: nothing reliable to base it on."
    lines = [f"Suggested: {conclusion}", "Based on: " + "; ".join(basis)]
    lines.append("Not known: " + ("; ".join(unknown) if unknown else "nothing flagged"))
    return "\n".join(lines)

if __name__ == "__main__":
    print(compose("Claims IT", ["instance verified 12 Nov"], ["queue dependency"]))
    print(compose("Claims IT", [], []))
