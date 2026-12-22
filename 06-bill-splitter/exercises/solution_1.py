# 1. Ask
distance = float(input("Distance (km): "))
per100 = float(input("Fuel for 100 km (litres): "))
price = float(input("Price of one litre: "))
people = int(input("People: "))

# 2. Calculate
fuel = distance * per100 / 100
total = fuel * price
each = total / people

# 3. Show
print(f"Total: {total:.2f}")
print(f"Each:  {each:.2f}")
