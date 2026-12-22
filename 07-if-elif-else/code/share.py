total = float(input("Total: "))
people = int(input("People: "))

if people < 1:
    print("I need at least one person.")
else:
    print(f"Each: {total / people:.2f}")
