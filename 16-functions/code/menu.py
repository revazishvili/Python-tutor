def line():
    print("=" * 24)

def title(text):
    line()
    print(text.center(24))
    line()

def item(name, price):
    """Show one line of the menu."""
    dots = "." * (24 - len(name) - len(str(price)))
    print(name + dots + str(price))

def menu(name, products):
    title(name)
    for product, price in products.items():
        item(product, price)
    line()

drinks = {"Espresso": 3, "Cappuccino": 4, "Iced tea": 12}
snacks = {"Cookie": 2, "Sandwich": 6}

menu("NIGHT CAFE", drinks)
menu("SNACKS", snacks)
