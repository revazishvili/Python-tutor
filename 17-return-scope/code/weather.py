def low_high(values):
    return min(values), max(values)

week = [12, 9, 15, 21, 18]
low, high = low_high(week)
print(f"From {low} to {high} degrees")
