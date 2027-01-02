# Exercises: episode 27

The program from the video is `code/cards.py`. Every solution here runs on its own.

## 1. Money
Write a class `Money`. Save the amount in cents, so there are no rounding surprises. `print` shows `$4.50`, and a plus adds two amounts.

Tip: `f"${self.cents / 100:.2f}"`

## 2. A playlist
Write a class `Playlist` with a list of songs. `len(songs)` tells how many there are, and `"Yellow" in songs` is `True` or `False`.

## 3. Challenge: time
Write a class `Time` with hours and minutes. `Time(1, 50) + Time(0, 30)` is `2:20`. Make `==` and `sorted` work, too.

Tip: save only the minutes. 1:50 is 110 minutes. `divmod(140, 60)` gives `(2, 20)`.

## Mini quiz
1. Which method does `print` use?
2. A class has no `__eq__`. Two cards have the same name and the same stamps. Are they equal?
3. Which method does `sorted` need?

Answers: 1) `__str__`. 2) No: without `__eq__`, Python only asks if it is the same object. 3) `__lt__`.
