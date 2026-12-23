"""window.py - is this moment inside an allowed window and outside a freeze?"""
from datetime import datetime, time

def allowed(now, days, start, end, freezes=()):
    if any(a <= now.date() <= b for a, b in freezes):
        return False
    if now.weekday() not in days:
        return False
    t = now.time()
    if start <= end:
        return start <= t < end
    return t >= start or t < end

if __name__ == "__main__":
    print(allowed(datetime(2026, 12, 5, 23, 30), {5, 6}, time(22), time(4)))
