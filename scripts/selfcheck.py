"""selfcheck.py - totals yes and no answers and names the weak area."""
AREAS = {"trust": range(0, 3), "sources": range(3, 6),
         "verification": range(6, 9), "automation": range(9, 12)}
GOOD = [True, True, False, True, True, False, True, True, True, True, True, True]

def weakest(answers):
    score = {a: sum(answers[i] == GOOD[i] for i in r) for a, r in AREAS.items()}
    return min(score, key=score.get), score

if __name__ == "__main__":
    print(weakest([False, True, True, True, False, True,
                   False, True, False, False, True, False]))
