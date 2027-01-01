from pathlib import Path

folder = Path(input("Folder: ").strip())

files = [file for file in folder.rglob("*") if file.is_file()]
files.sort(key=lambda file: file.stat().st_size, reverse=True)

for file in files[:3]:
    print(f"{file.stat().st_size / 1024:>10.1f} KB  {file}")
