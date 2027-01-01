from pathlib import Path

for file in sorted(Path("downloads").rglob("*")):
    print(file)
