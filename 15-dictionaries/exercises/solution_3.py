prices = {"coffee": 3, "tea": 2, "cake": 4}
total = 0

while True:
    product = input("What do you want? ").strip().lower()
    if product == "":
        break
    if product in prices:
        total += prices[product]
    else:
        print("Sorry, we don't have that.")

print(f"Total: {total}")
