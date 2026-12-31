from pathlib import Path

name = input("File: ").strip()

if Path(name).is_file():
    with open(name) as file:
        lines = file.readlines()
    words = sum(len(line.split()) for line in lines)
    print(f"{len(lines)} lines, {words} words")
else:
    print("I can't find this file.")
