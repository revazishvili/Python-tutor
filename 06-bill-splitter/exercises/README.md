# Exercises: episode 6

The finished project from the video is `code/bill.py`.

## 1. Trip splitter
Friends share the cost of fuel. Ask for the distance in kilometers, the fuel for 100 km in litres, the price of one litre, and the number of people. Show the total and one share.

`fuel = distance * per100 / 100`

Test: 200 km, 7 litres, 1.50, 3 people. Total 21.00, each 7.00

## 2. Show the tip
Add a line to `bill.py` that also shows the tip.

Test: 86.40, 15 %, 4 people. Tip 12.96

## 3. Challenge: find the lost cent on the trip
Use whole cents in the trip splitter, and show how many cents are left.

Test: 100 km, 10 litres, 1.00, 3 people. Each 3.33, cents left 1

## Mini quiz
1. `bill = 200`, `percent = 10`. What does `print(bill * percent / 100)` show?
2. What does `print(17 % 5)` show?
3. What does a line that starts with `#` do?

Answers: 1) 20.0. 2) 2. 3) Nothing. It is a comment, a note for people.
