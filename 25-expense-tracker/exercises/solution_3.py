import csv
from collections import Counter
from datetime import date
from pathlib import Path

FILE = Path("expenses.csv")
FIELDS = ["date", "category", "amount"]

def load():
    if not FILE.exists():
        return []
    with open(FILE, newline="") as file:
        return list(csv.DictReader(file))

def save(expenses):
    with open(FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, FIELDS)
        writer.writeheader()
        writer.writerows(expenses)

def ask_amount():
    while True:
        text = input("Amount: ").replace(",", ".")
        try:
            amount = float(text)
        except ValueError:
            print("Please type a number, like 4.50")
            continue
        if amount > 0:
            return amount
        print("It must be more than 0.")

def add(expenses):
    category = input("Category: ").strip().lower() or "other"
    amount = ask_amount()
    expenses.append({
        "date": date.today().isoformat(),
        "category": category,
        "amount": f"{amount:.2f}",
    })
    save(expenses)
    print("Saved.")

def report(expenses):
    totals = Counter()
    for row in expenses:
        totals[row["category"]] += float(row["amount"])
    everything = sum(totals.values())
    for category, total in totals.most_common():
        bar = "#" * round(30 * total / everything)
        print(f"{category:<12}{total:>8.2f}  {bar}")
    print(f"{'total':<12}{everything:>8.2f}")

def month(expenses):
    text = input("Month, like 2026-12: ").strip()
    rows = [row for row in expenses if row["date"].startswith(text)]
    report(rows)

def weekdays(expenses):
    totals = Counter()
    how_many = Counter()
    for row in expenses:
        day = date.fromisoformat(row["date"]).strftime("%A")
        totals[day] += float(row["amount"])
        how_many[day] += 1
    for day, total in totals.most_common():
        print(f"{day:<12}{total / how_many[day]:>8.2f}")

expenses = load()
actions = {"add": add, "report": report, "month": month, "weekdays": weekdays}

while True:
    choice = input("add, report, month, weekdays or quit? ").strip().lower()
    if choice == "quit":
        break
    elif choice in actions:
        actions[choice](expenses)
    else:
        print("I don't know that.")
