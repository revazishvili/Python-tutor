class Card:
    def __init__(self, name):
        self.name = name
        self.stamps = 0

    def buy(self):
        self.stamps += 1
        if self.stamps == 5:
            print(f"{self.name}: this coffee is free!")
            self.stamps = 0

    def show(self):
        full = "●" * self.stamps
        empty = "○" * (5 - self.stamps)
        print(f"{self.name:<6}", full + empty)

cards = {}

while True:
    name = input("Who buys? ").strip().title()
    if name == "":
        break
    if name not in cards:
        cards[name] = Card(name)
    cards[name].buy()
    cards[name].show()

print("Cards today:", len(cards))
for card in cards.values():
    card.show()
