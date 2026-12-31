import csv

totals = {}

with open("sales.csv", newline="") as file:
    for row in csv.DictReader(file):
        product = row["product"]
        price = float(row["price"])
        totals[product] = totals.get(product, 0) + price

for product, total in totals.items():
    print(f"{product:<12}{total:>8.2f}")

with open("report.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["product", "total"])
    for product in sorted(totals, key=totals.get, reverse=True):
        writer.writerow([product, totals[product]])
