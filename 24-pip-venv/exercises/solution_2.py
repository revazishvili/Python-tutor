from rich.console import Console
from rich.table import Table

table = Table("Product", "Price", title="My prices")
total = 0

while True:
    product = input("Product: ").strip()
    if product == "":
        break
    try:
        price = float(input("Price: "))
    except ValueError:
        print("Please type a number, like 3.50")
        continue
    table.add_row(product, f"{price:.2f}")
    total += price

table.add_row("Total", f"{total:.2f}")
Console().print(table)
