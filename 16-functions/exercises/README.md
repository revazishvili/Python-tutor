# Exercises: episode 16

The code from the video is in `code/`: `menu.py` is the menu of the café, `tags.py` makes the price tags, `hello.py` is the first function, `dice.py` rolls a dice.

## 1. Stars
Write a function `stars(count)` that shows as many stars as you want. Then draw a triangle with it, from 1 to 5.

Test: `stars(3)` shows `***`

## 2. Countdown
Write a function `countdown(start)`. It counts down to 1 and then shows `Go!`

Test: `countdown(3)` shows 3, 2, 1, Go!

## 3. Challenge: a bar chart
Write a function `bar(name, votes)` that shows the name and one `#` for every vote. Use it for every pair in a dictionary. All bars should start in the same column.

Tip: `name.ljust(8)` fills the text with spaces until it has 8 characters.

Test: pizza 7, sushi 4, salad 2

## Mini quiz
1. A function `hi()` shows `Hi`. There are two calls. How many times do you see it?
2. `print("A")`, then a function that prints B, then `print("C")`, then the call. Which order?
3. `def double(number): print(number * 2)`. What does `double("ha")` show?

Answers: 1) 2 times. 2) A C B. 3) haha.
