# Exercises: episode 18

The code from the video is in `code/`: `post.py` analyzes a post, `guests.py` cleans a list of names, `sale.py` shows a loop as one line.

## 1. Numbers with a 7
Make a list of all numbers from 1 to 100 that end with 7. One line is enough.

Tip: `n % 10` gives you the last digit.

Test: the first one is 7, the last one is 97, and there are 10.

## 2. Palindrome
Write a function `is_palindrome(word)` that returns `True` if the word is the same in both directions. Capital letters should not matter.

Test: `Racecar` True, `level` True, `Python` False

## 3. Challenge: usernames
Write a function `username(name)` that returns a clean username: small letters, only letters and digits, a dot instead of the spaces between the names.

Tip: `letter.isalnum()` is `True` for letters and digits.

Test: `  Maya O'Neil ` becomes `maya.oneil`, `Ben Smith 2` becomes `ben.smith.2`

## Mini quiz
1. What does `[n * 10 for n in [1, 2, 3]]` give you?
2. `names = ["Al", "Barbara", "Cy"]`. How long is `[n for n in names if len(n) > 2]`?
3. `name = " Eva "`, then `name.strip()`. What is `len(name)`?

Answers: 1) [10, 20, 30]. 2) 1. 3) 5, the clean text was never saved.
