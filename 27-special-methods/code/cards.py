class Card:
    def __init__(self, name, stamps=0):
        self.name = name
        self.stamps = stamps

    def __str__(self):
        full = "●" * self.stamps
        empty = "○" * (5 - self.stamps)
        return f"{self.name} {full}{empty}"

    def __repr__(self):
        return f"Card('{self.name}', {self.stamps})"

    def __eq__(self, other):
        if not isinstance(other, Card):
            return False
        same_name = self.name == other.name
        return same_name and self.stamps == other.stamps

    def __lt__(self, other):
        return self.stamps < other.stamps

    def __add__(self, other):
        return Card(self.name, self.stamps + other.stamps)

class Shop:
    def __init__(self, cards):
        self.cards = cards

    def __len__(self):
        return len(self.cards)

    def __contains__(self, name):
        return name in [card.name for card in self.cards]

maya = Card("Maya", 3)
leo = Card("Leo", 1)
shop = Shop([maya, leo])
print(len(shop), "cards")
print("Maya" in shop)
print("Zoe" in shop)
