# Exercises: episode 17

The code from the video is in `code/`: `cinema.py` sells tickets (with the useful function `ask_number`), `total.py` is the repaired total, `club.py`, `weather.py`, `coffee.py`, `scope.py` and `score.py` are the small examples.

## 1. Area
Write a function `area(width, height)` that returns the area. Use it for two rooms, and show both areas and their sum.

Test: 4 x 5 and 3 x 3. Areas 20 and 9, together 29

## 2. Even or not
Write a function `is_even(number)` that returns `True` or `False`. Then show all even numbers from 1 to 10 with it.

Tip: `number % 2 == 0` already is `True` or `False`.

## 3. Challenge: password strength
Write a function `strength(password)` that returns `weak`, `ok` or `strong`. Give one point each for: 12 or more characters, a digit, a capital letter. 0 or 1 point is weak, 2 is ok, 3 is strong.

Tip: go through the letters with a loop. `letter.isdigit()` and `letter.isupper()` help.

Test: `hello` weak, `Hello2027` ok, `PurpleTiger2027` strong. Never type a real password into a practice program.

## Mini quiz
1. `def double(n): return n * 2`. What does `print(double(double(3)))` show?
2. `def hello(): print("Hi")`, then `x = hello()`. What is in `x`?
3. `n = 1`, a function sets `n = 5` inside, you call it. What does `print(n)` show?

Answers: 1) 12. 2) None. 3) 1, the `n` inside the function is a different one.
