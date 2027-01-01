# Exercises: episode 25

The finished app from the video is `code/expenses.py`, with the practice data in `code/expenses.csv`. Delete the CSV file to start with your own data.

The solutions are complete programs. The practice data is next to them.

## 1. Undo
Add a command `undo` that removes the last expense. If there is nothing to remove, say so.

## 2. Limits
Give some categories a limit for each month, for example `LIMITS = {"coffee": 30, "fun": 50}`. After every new expense, show a warning if the category is over its limit in this month.

## 3. Challenge: days of the week
On which day of the week do you spend the most? Show the average expense for every day.

Tip: `date.fromisoformat("2026-12-29").strftime("%A")` is `Tuesday`. Count the amount and how many there were.

## Mini quiz
1. `c = Counter()`, `c["tea"] += 2`, `c["tea"] += 3`. What is `c["tea"]`?
2. `name = "".strip() or "other"`. What is in `name`?
3. Food is 25 of 100 dollars. What is `round(20 * 25 / 100)`?

Answers: 1) 5. 2) other. 3) 5.
