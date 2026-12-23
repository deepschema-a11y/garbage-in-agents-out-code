"""trust.py - assigns a trust level from facts about a CI."""
from datetime import date

def trust(ci, today, window=14):
    fresh = ci.get("last_seen") and (today - ci["last_seen"]).days <= window
    if not fresh or not ci.get("owner") or ci.get("conflict"):
        return "unverified"
    verified = ci.get("verified_on") and (today - ci["verified_on"]).days <= 180
    return "verified" if verified and ci.get("environment") else "usable"

if __name__ == "__main__":
    print(trust({"last_seen": date(2026, 3, 1), "owner": "ana",
                 "environment": "Production", "verified_on": date(2026, 1, 9)},
                date(2026, 3, 5)))
