pin = ""
tries = 0

while pin != "2580" and tries < 3:
    pin = input("PIN: ")
    tries += 1

if pin == "2580":
    print("Welcome!")
else:
    print("Card blocked.")
