# Exercises: episode 26

The program from the video is `code/cards.py`. Every solution here runs on its own.

## 1. A lamp
Write a class `Lamp` with a name. It starts switched off. The method `switch()` turns it on, and the next time off again. Make two lamps and show that they don't change each other.

Tip: `self.on = not self.on`

## 2. A bank account
Write a class `Account` with `deposit(amount)` and `withdraw(amount)`. Nobody can take out more than there is, and no amount can be 0 or less.

## 3. Challenge: cards that survive
Save all coffee cards in `cards.json` when the program ends, and load them at the start.

Tip: JSON doesn't know your class. Save a dictionary like `{"Maya": 3, "Leo": 1}`, and build the cards again from it.

## Mini quiz
1. `maya = Card("Maya")`: which one is the class, and which one is the object?
2. Anna buys two coffees. How many stamps are on Ben's new card?
3. Who calls `__init__`?

Answers: 1) `Card` is the class, `maya` is the object. 2) 0. 3) Python, every time you make a new object.
