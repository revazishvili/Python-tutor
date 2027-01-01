from pathlib import Path

GROUPS = {
    "jpg": "pictures",
    "png": "pictures",
    "gif": "pictures",
    "mp3": "music",
    "wav": "music",
    "pdf": "documents",
    "txt": "documents",
}

folder = Path("downloads")

for file in sorted(folder.iterdir()):
    if file.is_file():
        target = folder / GROUPS.get(file.suffix[1:].lower(), "other")
        target.mkdir(exist_ok=True)
        file.rename(target / file.name)
        print(f"{file.name:<12} -> {target}")
