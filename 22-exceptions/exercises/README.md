# Exercises: episode 22

The code from the video is in `code/`: `atm.py` is the cash machine, `total.py` adds prices, `age.py` shows why `except` needs a name, `machine.py` shows `finally`, `settings.py` has two nets (try it with the broken `settings.json`).

## 1. A calculator that survives
Ask for two numbers and divide them. If one of them is not a number, or if the second one is 0, show a friendly message.

Test: 10 and 4 shows 2.5, 10 and 0 shows `You can't divide by zero.`, 10 and x shows `Please type numbers.`

## 2. Real dates
Write a function `ask_date()` that asks until the user types a real date like `2027-03-15`, and returns it.

Tip: `from datetime import date`, then `date.fromisoformat(text)`. It raises a `ValueError` if the date is wrong.

Test: `tomorrow`, `2027-02-30`, `2027-03-15`. Only the last one is accepted.

## 3. Challenge: broken rows
`prices.csv` in this folder has good and broken rows. Add up all good prices, and show how many rows were broken. The program must not stop.

Test: total 15.50, 2 broken rows

## Mini quiz
1. In a `try`, the lines are `print("A")`, `int("x")`, `print("B")`. The `except ValueError` shows C. What do you see?
2. `print({"a": 1}["b"])` is in a `try` with `except ValueError`. Is it caught?

Answers: 1) A C. 2) No, it is a `KeyError`.
