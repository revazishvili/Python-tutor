class Card:
    def __init__(self, name):
        self.name = name
        self.stamps = 0

    def buy(self):
        self.stamps += 1

maya = Card("Maya")
maya.buy()
