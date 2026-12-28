prices = {"coffee": 3, "tea": 2, "cake": 4}

for product, price in prices.items():
    print(f"{product}: {price} dollars")

print("Total:", sum(prices.values()))
