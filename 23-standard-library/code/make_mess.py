from pathlib import Path
import shutil

folder = Path("downloads")
shutil.rmtree(folder, ignore_errors=True)
folder.mkdir()

names = ["beach.jpg", "cat.jpg", "invoice.pdf", "song.mp3",
         "report.pdf", "notes.txt", "README"]
for name in names:
    (folder / name).write_text("test")
print(len(names), "files are in", folder)
