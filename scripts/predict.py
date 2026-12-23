"""predict.py - score a predicted impact set against what really broke."""
def score(predicted, actual):
    hit = len(predicted & actual)
    return {"found": round(hit / len(actual), 2) if actual else None,
            "false_alarms": sorted(predicted - actual),
            "missed": sorted(actual - predicted)}

if __name__ == "__main__":
    print(score({"claims", "reporting"}, {"claims", "intake", "reporting"}))
