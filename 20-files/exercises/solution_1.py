from pathlib import Path

FILE = "runs.txt"

runs = 0
if Path(FILE).exists():
    with open(FILE) as file:
        runs = int(file.read())

runs += 1
print(f"Run number {runs}")

with open(FILE, "w") as file:
    file.write(str(runs))
