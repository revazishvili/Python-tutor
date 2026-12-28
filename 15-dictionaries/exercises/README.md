# Exercises: episode 15

The code from the video is in `code/`: `trainer.py` is the word trainer, `count.py` counts words, `prices.py` shows a loop, `users.py` is a dictionary inside a dictionary, `call.py` is the repaired contact list.

## 1. Capitals
Make a dictionary with five countries and their capitals. Ask for a country and show its capital. If you don't have it, show `I don't know that one.`

Test: `japan` shows Tokyo, `atlantis` shows I don't know that one.

## 2. Count the letters
Ask for a word and count every letter. Show the letters from A to Z.

Test: `banana` gives a: 3, b: 1, n: 2

## 3. Challenge: a small shop
Make a dictionary with prices. Ask what the user wants until they press Enter. Show the total at the end. If the shop doesn't have it, say so.

Test: coffee 3, tea 2, cake 4. Type: coffee, cake, pizza, coffee, then Enter. The total is 10.

## Mini quiz
1. `ages = {"Ben": 20, "Mia": 31}`, then `ages["Ben"] = 21`. What is `len(ages)`?
2. `stock = {"tea": 5}`. What does `stock.get("milk", 0)` give you?
3. `capitals = {"Japan": "Tokyo"}`. Is `"Tokyo" in capitals` True or False?

Answers: 1) 2. 2) 0. 3) False, `in` looks at the keys.
