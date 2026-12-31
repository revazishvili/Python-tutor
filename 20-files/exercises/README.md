# Exercises: episode 20

The code from the video is in `code/`: `contacts.py` remembers your contacts, `diary.py` adds a day to `diary.txt`, `notes.py` and `read.py` write and read a file, `score.py` saves a number, `missing.py` checks if a file is there.

## 1. How often?
Write a program that shows how often you started it. It keeps the number in the file `runs.txt`.

Test: the first run shows `Run number 1`, the next one `Run number 2`

## 2. Lines and words
Ask for the name of a text file. Show how many lines and how many words it has. If the file is not there, say so.

Tip: use the file `notes.txt` from the video. It has 2 lines and 4 words.

## 3. Challenge: a to-do list that remembers
Commands: `add`, `done`, `list`, `quit`. Every task is one line in `todo.txt`. After a restart, all tasks are still there.

Tip: load the file into a list at the start, and save the complete list after every change.

## Mini quiz
1. A program opens `log.txt` with `"a"` and writes one line. You run it three times. How many lines are there?
2. The same with `"w"`. How many lines now?

Answers: 1) 3. 2) 1, every run empties the file first.
