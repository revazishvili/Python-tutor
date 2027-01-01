import csv
from collections import Counter
from datetime import date
from pathlib import Path

FILE = Path("expenses.csv")
FIELDS = ["date", "category", "amount"]
LIMITS = {"coffee": 30, "fun": 50}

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

def check_limit(expenses, category):
    this_month = date.today().isoformat()[:7]
    spent = sum(
        float(row["amount"]) for row in expenses
        if row["category"] == category and row["date"].startswith(this_month)
    )
    if category in LIMITS and spent > LIMITS[category]:
        print(f"Careful! {spent:.2f} for {category}, your limit is {LIMITS[category]}.")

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
    check_limit(expenses, category)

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

expenses = load()
actions = {"add": add, "report": report, "month": month}

while True:
    choice = input("add, report, month or quit? ").strip().lower()
    if choice == "quit":
        break
    elif choice in actions:
        actions[choice](expenses)
    else:
        print("I don't know that.")
