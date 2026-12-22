# Exercises: episode 11

Files from the video: `code/sale.py`, `code/piggy.py`, `code/banana.py`.

Here are three broken programs. Find the bug before you open the solution.

1. `broken_1.py` crashes. There are two bugs: fix one, run it, then fix the next one. Test: 2 days have 48 hours.
2. `broken_2.py` lies. Put a breakpoint on `total += number` and use the debugger. Test: 15.
3. `broken_3.py` never stops. Press Ctrl + C to stop it. Test: 5, 4, 3, 2, 1.

## Debugger keys in VS Code
- Click left of a line number: breakpoint on or off
- F5: start, or go on to the next breakpoint
- F10: one line further
- Shift + F5: stop

## Mini quiz
1. Which part of an error do you read first?
2. `n = 1`, then `while n < 4:` with `print(n)` inside, and `n += 1` outside. What happens?

Answers: 1) The last line. 2) It never stops, because `n` does not change inside the loop.
