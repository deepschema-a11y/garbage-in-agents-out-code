"""routing_cost.py - yearly cost of reassignment caused by bad CI data."""
def yearly_cost(incidents, reassign_rate, share_from_data, minutes, hourly):
    wasted = incidents * reassign_rate * share_from_data
    return round(wasted * minutes / 60 * hourly)

if __name__ == "__main__":
    print(f"{yearly_cost(48000, 0.22, 0.4, 35, 60):,}")
