"""upkeep.py - rough yearly hours to keep a set of record types current."""
def hours(types):
    """types: {name: (count, changes_per_year, minutes_per_change, manual_share)}"""
    return {n: round(c * ch * m * share / 60)
            for n, (c, ch, m, share) in types.items()}

if __name__ == "__main__":
    print(hours({"instances": (200, 4, 10, 1.0), "servers": (3000, 6, 5, 0.05)}))
