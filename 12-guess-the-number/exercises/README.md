# Exercises: episode 12

The finished game from the video is `code/game.py`. The test of the trick is `code/proof.py`.

## 1. Game over
The player has only 7 tries. After the last wrong guess, show `Game over. It was 42.` with the real number.

Test: put `secret = 42` in first, and guess 1 seven times.

## 2. Easy or hard
Ask `Easy or hard?` at the start. Easy: 1 to 10. Hard: 1 to 1000.

## 3. Challenge: the computer guesses
You think of a number from 1 to 100. The computer shows a guess, and you answer `h` (higher), `l` (lower) or `y` (yes).
Always take the middle, like `code/proof.py`.

Test: think of 42. The computer finds it in 7 guesses: 50, 25, 37, 43, 40, 41, 42.

## Mini quiz
1. Which numbers can `random.randint(1, 6)` give you?
2. The numbers go from 1 to 1000. How many guesses do you need at most, if you always take the middle?

Answers: 1) 1 to 6, the end is included. 2) 10.
