"""priority.py - orders services for repair. Scores are 1 to 5."""
def rank(services):
    """services: {name: (harm, activity, owner_engagement)}"""
    score = {n: h * a * e for n, (h, a, e) in services.items()}
    return sorted(score, key=score.get, reverse=True)

if __name__ == "__main__":
    print(rank({"claims": (5, 4, 4), "payroll": (5, 2, 2), "intranet": (2, 3, 5)}))
