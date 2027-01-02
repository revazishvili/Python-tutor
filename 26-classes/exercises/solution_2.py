class Account:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        if amount <= 0:
            print("The amount must be more than 0.")
            return
        self.balance += amount
        self.show()

    def withdraw(self, amount):
        if amount <= 0:
            print("The amount must be more than 0.")
        elif amount > self.balance:
            print(f"Sorry, there are only {self.balance} dollars.")
        else:
            self.balance -= amount
            self.show()

    def show(self):
        print(f"{self.owner}: {self.balance} dollars")


maya = Account("Maya")
maya.deposit(100)
maya.withdraw(30)
maya.withdraw(500)
maya.deposit(-5)
