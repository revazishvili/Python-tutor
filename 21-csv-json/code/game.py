import json
from pathlib import Path

FILE = "game.json"

if Path(FILE).exists():
    with open(FILE) as file:
        player = json.load(file)
else:
    player = {"name": "Maya", "level": 1, "items": []}

player["level"] += 1
player["items"].append(input("You found: "))
print(player)

with open(FILE, "w") as file:
    json.dump(player, file, indent=2)
