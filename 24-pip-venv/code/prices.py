from rich.console import Console
from rich.table import Table

table = Table("Product", "Price", title="Cozy Cafe")
table.add_row("Coffee", "3.50")
table.add_row("Cake", "4.00")

Console().print(table)
