from pathlib import Path

folder = Path("downloads")

for file in sorted(folder.iterdir()):
    if file.is_file():
        target = folder / (file.suffix[1:] or "other")
        target.mkdir(exist_ok=True)
        file.rename(target / file.name)
        print(f"{file.name:<12} -> {target}")
