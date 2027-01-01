# Exercises: episode 23

The code from the video is in `code/`: `make_mess.py` creates a practice folder, `tidy.py` cleans it, `show.py` lists the result, `helpers.py` is your own module and `paint.py` uses it.

Always start with the practice folder. Before you use a program on real files, make a copy of them.

## 1. Next birthday
Ask for a birthday like `1998-04-12`. Show how many days it is until the next one.

Tip: `birthday.replace(year=2027)` gives you the same day in another year. If it is already over, take the next year. People born on 29 February need an extra idea: try it with `try`.

## 2. The biggest files
Show the three biggest files in a folder, with their size in KB.

Tip: `file.stat().st_size` is the size in bytes. `folder.rglob("*")` also looks into all subfolders.

## 3. Challenge: smart groups
Change `tidy.py`: pictures (`jpg`, `png`, `gif`) go to `pictures`, `mp3` and `wav` to `music`, `pdf` and `txt` to `documents`, and everything else to `other`.

Tip: a dictionary from ending to group, and `get` with a plan B.

## Mini quiz
1. After `from random import choice`, how do you use it?
2. When does the code under `if __name__ == "__main__":` run?

Answers: 1) `choice(x)`. 2) Only if you start this file directly.
