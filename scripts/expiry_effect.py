"""expiry_effect.py - share of records still verified as months pass."""
from datetime import date, timedelta

def still_verified(dates, today, days=180):
    return round(sum((today - d).days <= days for d in dates) / len(dates), 2)

if __name__ == "__main__":
    start = date(2026, 1, 1)
    dates = [start + timedelta(days=15 * i) for i in range(12)]
    for month in (6, 9, 12):
        print(month, still_verified(dates, date(2026, month, 28)))
