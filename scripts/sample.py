"""sample.py - a repeatable random sample and its accuracy with a rough range."""
import random

def pick(ids, n=50, seed=202612):
    return random.Random(seed).sample(sorted(ids), min(n, len(ids)))

def accuracy(correct, n):
    p = correct / n
    margin = 1.96 * (p * (1 - p) / n) ** 0.5
    return round(p, 2), round(max(p - margin, 0), 2), round(min(p + margin, 1), 2)

if __name__ == "__main__":
    print(accuracy(43, 50))
