shop = "Corner Cafe"
coffee = 3.5
cake = 4.5

total = coffee * 2 + cake
tip = total * 0.1

print(shop.upper())
print("-" * 20)
print(f"Total: {total:.2f}")
print(f"Tip:   {tip:.2f}")
print(f"Pay:   {total + tip:.2f}")
