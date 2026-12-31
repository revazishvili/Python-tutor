import csv

days = {}

with open("sales.csv", newline="") as file:
    for row in csv.DictReader(file):
        days[row["date"]] = days.get(row["date"], 0) + float(row["price"])

for day, total in days.items():
    print(f"{day}{total:>8.2f}")
print("Best day:", max(days, key=days.get))
