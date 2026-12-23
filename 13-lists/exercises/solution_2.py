items = []

while True:
    item = input("Add, or -remove: ").strip().lower()
    if item == "":
        break
    if item.startswith("-"):
        name = item[1:].strip()
        if name in items:
            items.remove(name)
            print(f"Removed {name}.")
        else:
            print(f"{name} is not on the list.")
        continue
    if item in items:
        print("Already on the list.")
        continue
    items.append(item)

print(f"To buy: {len(items)}")
for item in sorted(items):
    print(f"- {item}")
