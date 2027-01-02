import json
from pathlib import Path

FILE = Path("cards.json")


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

def load():
    cards = {}
    if FILE.exists():
        for name, stamps in json.loads(FILE.read_text()).items():
            cards[name] = Card(name)
            cards[name].stamps = stamps
    return cards


def save(cards):
    data = {name: card.stamps for name, card in cards.items()}
    FILE.write_text(json.dumps(data, indent=2))


cards = load()

while True:
    name = input("Who buys? ").strip().title()
    if name == "":
        break
    if name not in cards:
        cards[name] = Card(name)
    cards[name].buy()
    cards[name].show()

save(cards)
