import csv
import json
from pathlib import Path

name = input("CSV file: ").strip()

if Path(name).is_file():
    with open(name, newline="") as file:
        rows = list(csv.DictReader(file))
    target = Path(name).with_suffix(".json")
    with open(target, "w") as file:
        json.dump(rows, file, indent=2)
    print(f"{len(rows)} rows are now in {target}")
else:
    print("I can't find this file.")
