class Lamp:
    def __init__(self, name):
        self.name = name
        self.on = False

    def switch(self):
        self.on = not self.on
        print(f"{self.name}: {'on' if self.on else 'off'}")


kitchen = Lamp("Kitchen")
desk = Lamp("Desk")

kitchen.switch()
kitchen.switch()
kitchen.switch()
desk.switch()
