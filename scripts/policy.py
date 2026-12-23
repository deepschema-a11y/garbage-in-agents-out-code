"""policy.py - what an agent may do, given the action and data trust."""
POLICY = {"suggest_assignment": ("auto", "auto", "suggest"),
          "score_change": ("auto", "flag", "review"),
          "restart_test": ("auto", "approve", "block"),
          "act_production": ("approve", "block", "block")}
LEVEL = {"verified": 0, "usable": 1, "unverified": 2}

def decide(action, trust):
    row = POLICY.get(action)
    return row[LEVEL.get(trust, 2)] if row else "block"

if __name__ == "__main__":
    print(decide("restart_test", "usable"), decide("delete", "verified"))
