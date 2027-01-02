class Money:
    def __init__(self, cents):
        self.cents = cents

    def __str__(self):
        return f"${self.cents / 100:.2f}"

    def __add__(self, other):
        return Money(self.cents + other.cents)


coffee = Money(450)
cake = Money(375)
print(coffee)
print(coffee + cake)
