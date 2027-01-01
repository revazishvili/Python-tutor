import csv
from pathlib import Path

import segno

folder = Path("codes")
folder.mkdir(exist_ok=True)

with open("links.csv", newline="") as file:
    for row in csv.DictReader(file):
        target = folder / f"{row['name']}.png"
        segno.make_qr(row["link"]).save(str(target), scale=12)
        print("Saved:", target)
