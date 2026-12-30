def coffee(size="medium", sugar=0):
    return f"One {size} coffee, sugar: {sugar}"

print(coffee())
print(coffee("large"))
print(coffee(sugar=2))
