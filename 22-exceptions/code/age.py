text = input("Your age: ")

try:
    age = float(text)
    print(f"Next year: {age + 1}")
except ValueError:
    print("That is not a number.")
