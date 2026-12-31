from pathlib import Path

if Path("diray.txt").exists():
    print("Found it")
else:
    print("There is no diary yet")
