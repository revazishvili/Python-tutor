# Exercises: episode 14

The code from the video is in `code/`: `race.py` is the race, `door.py` is the party door, `players.py` shows unpacking, `shop.py` compares two days.

## 1. Different words
Ask for a sentence. Show how many words it has, and how many different words. `The` and `the` are the same word.

Tip: `text.split()` without anything in the brackets cuts at every space.

Test: `the cat and the dog and the fish` has 8 words, 5 different ones.

## 2. Lottery
Pick 6 different random numbers from 1 to 49 and show them in order.

Tip: start with an empty set and add numbers while it has less than 6.

## 3. Challenge: films for two
Two friends type their favorite films, with commas. Show the films that both like, and the films that only the first one likes.

Test: `Up, Alien, Coco` and `coco, up, Heat`. Both: coco, up. Only the first: alien.

## Mini quiz
1. What does `print(len({1, 2, 2, 3, 3, 3}))` show?
2. `x, y = 10, 20`, then `x, y = y, x`. What is `x`?
3. `a = [1, 2]`, `b = (1, 2)`. Which line gives an error, `a[0] = 9` or `b[0] = 9`?

Answers: 1) 3. 2) 20. 3) `b[0] = 9`, a tuple never changes.
