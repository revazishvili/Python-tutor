items = []

while True:
    item = input("Add: ").strip().lower()
    if item == "":
        break
    if item in items:
        print("Already on the list.")
        continue
    items.append(item)

print(f"To buy: {len(items)}")
for number, item in enumerate(sorted(items), 1):
    print(f"{number}. {item}")
