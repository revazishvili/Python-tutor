import csv
from collections import defaultdict
from pathlib import Path

FILE = Path("expenses.csv")


def load(path):
    """Read every expense from a CSV file."""
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def total_by_category(expenses):
    """Add up the money spent in each category."""
    totals = defaultdict(float)
    for item in expenses:
        totals[item["category"]] += float(item["amount"])
    return totals


def show(totals):
    """Print one bar per category, biggest first."""
    ranked = sorted(totals.items(), key=lambda t: -t[1])
    for name, amount in ranked:
        bar = "█" * round(amount / 20)
        print(f"{name:<10}{amount:>8.2f}  {bar}")
    print(f"{'TOTAL':<10}{sum(totals.values()):>8.2f}")


if __name__ == "__main__":
    show(total_by_category(load(FILE)))
