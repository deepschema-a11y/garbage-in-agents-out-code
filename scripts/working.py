"""working.py - which user sites are in working hours at a given UTC hour."""
SITES = {"Leeds": 0, "Pune": 5.5, "Denver": -7}

def working(utc_hour, start=8, end=18):
    return [s for s, off in SITES.items() if start <= (utc_hour + off) % 24 < end]

if __name__ == "__main__":
    for h in (3, 10, 16):
        print(h, working(h))
