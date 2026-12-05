HOURS_IN_DAY: int = 24

def arrival_hour(hour: int, hours: int) -> int:
    return (hour + hours) % HOURS_IN_DAY

arrival: int = arrival_hour(22, 8)

print("Arrival hour:", arrival)

assert arrival == 6 and 0 <= arrival <= 23