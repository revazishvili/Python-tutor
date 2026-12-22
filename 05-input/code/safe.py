try:
    price = float(input("Price: "))
    print(f"Two cost {price * 2:.2f}")
except ValueError:
    print("Please type a number, like 3.50")
