total = 0

while True:
    choice = input("coffee, tea or exit? ").strip().lower()
    if choice == "exit":
        break
    elif choice == "coffee":
        total += 3.50
    elif choice == "tea":
        total += 2.50
    else:
        print("Sorry, we don't have that.")

print(f"Total: {total:.2f}")
