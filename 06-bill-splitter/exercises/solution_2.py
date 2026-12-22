# 1. Ask
bill = float(input("Bill: ").replace(",", "."))
percent = float(input("Tip %: ").replace("%", ""))
people = int(input("People: "))

# 2. Calculate
tip = bill * percent / 100
total = bill + tip
cents = round(total * 100)
each = cents // people / 100
left = cents % people

# 3. Show
print(f"Tip:   {tip:.2f}")
print(f"Total: {total:.2f}")
print(f"Each:  {each:.2f}")
print(f"Cents left: {left}")
