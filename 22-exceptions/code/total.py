total = 0

while True:
    text = input("Price: ")
    if text == "":
        break
    try:
        total += float(text)
    except ValueError:
        print("That is not a number. Try again.")

print(f"Total: {total:.2f}")
