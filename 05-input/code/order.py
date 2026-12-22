item = input("Item: ")
price = float(input("Price: ").replace(",", "."))
count = int(input("How many? "))

total = price * count
print(f"{count} x {item} = {total:.2f}")
