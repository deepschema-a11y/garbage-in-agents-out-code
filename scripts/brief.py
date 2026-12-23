"""brief.py - a plain status paragraph from the four numbers."""
def brief(ready, scope, accuracy, reversed_share, oldest_days):
    return (f"{ready} of {scope} priority services meet the data test. "
            f"Sampled accuracy is {accuracy:.0%}. "
            f"{reversed_share:.1%} of automated actions were reversed. "
            f"The oldest open data finding is {oldest_days} days old.")

if __name__ == "__main__":
    print(brief(31, 40, 0.88, 0.021, 34))
