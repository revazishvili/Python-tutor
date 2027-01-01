import csv

total = 0
broken = 0

with open("prices.csv", newline="") as file:
    for row in csv.DictReader(file):
        try:
            total += float(row["price"])
        except ValueError:
            broken += 1
            print("Broken row:", row)

print(f"Total: {total:.2f}")
print(f"Broken rows: {broken}")
