# Exercises: episode 13

The code from the video is in `code/`: `shopping.py` is the finished shopping list, `backup.py` is the repaired backup, and `clean.py` keeps only the good scores.

## 1. Five numbers
Ask for five numbers and put them in a list. Show the biggest one and the average.

Test: 4, 8, 15, 16, 7. Biggest 16.0, average 10.0

## 2. Remove things, too
Change the shopping list. If the user types `-milk`, remove milk from the list. If it is not on the list, say so.

Tip: `item.startswith("-")` is `True` or `False`, and `item[1:]` is the text without the first character.

Test: milk, eggs, -milk, -bread, then Enter. The list shows `To buy: 1` and eggs.

## 3. Challenge: the winner
Ask for names until the user presses Enter. Pick a random winner, then a second one. The same person can't win twice.

Tip: `random.choice(names)` picks one value from a list.

## Mini quiz
1. `pets = ["cat", "dog", "fish"]`. What is `pets[-1]`?
2. `a = [1, 2]`, `b = a`, `b.append(3)`. How many values are in `a`?
3. `n = [5, 10, 15, 20]`. What is `n[1:3]`?

Answers: 1) fish. 2) 3, both names belong to the same list. 3) [10, 15], the end is not included.
