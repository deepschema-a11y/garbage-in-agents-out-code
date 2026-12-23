"""asof.py - the value of a field on a given date, from its change history."""
def value_on(history, when):
    """history: list of (iso_date, new_value), any order."""
    past = [v for d, v in sorted(history) if d <= when]
    return past[-1] if past else None

if __name__ == "__main__":
    h = [("2026-01-05", "Test"), ("2026-07-09", "Production")]
    print(value_on(h, "2026-03-01"), value_on(h, "2026-08-01"))
