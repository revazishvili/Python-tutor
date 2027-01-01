def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("The amount must be more than 0.")
    if amount > balance:
        raise ValueError(f"You only have {balance:.2f}.")
    return balance - amount

def ask_amount():
    while True:
        text = input("Take out: ").replace(",", ".")
        try:
            return float(text)
        except ValueError:
            print("Please type a number, like 20 or 7.50")

balance = 100.0
while balance > 0:
    amount = ask_amount()
    try:
        balance = withdraw(balance, amount)
    except ValueError as error:
        print("Sorry.", error)
    else:
        print(f"Done. {balance:.2f} left.")

print("Your account is empty.")
