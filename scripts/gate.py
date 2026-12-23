"""gate.py - may this agent action be enabled?"""
def may_enable(evidence):
    """evidence: accuracy, cases, ready_share, owner, rollback_tested."""
    reasons = []
    if evidence.get("cases", 0) < 100:
        reasons.append("too few test cases")
    if evidence.get("accuracy", 0) < 0.95:
        reasons.append("accuracy below bar")
    if evidence.get("ready_share", 0) < 0.8:
        reasons.append("data not ready")
    for k in ("owner", "rollback_tested"):
        if not evidence.get(k):
            reasons.append(f"no {k}")
    return reasons
