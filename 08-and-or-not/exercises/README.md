# Exercises: episode 8

Files from the video: `code/delete.py`, `code/ride.py`.
`delete.py` only prints messages. It never deletes anything.

## 1. Free museum
Ask for the age and if the person is a student. The museum is free for people under 18, or for students.

Test: 15 and no is free, 30 and yes is free, 30 and no is full price.

## 2. Beach day
Ask for the temperature and if it is raining. A good beach day is warmer than 24 degrees, and not raining.

Test: 28 and no is good, 28 and yes is not, 20 and no is not.

## 3. Challenge: leap year
A leap year has 366 days. A year is a leap year if

- you can divide it by 4, and not by 100
- or you can divide it by 400

Help: `year % 4 == 0` is True when you can divide the year by 4.

Test: 2024 yes, 2023 no, 1900 no, 2000 yes.

## Mini quiz
1. What does `print(5 > 3 and 2 > 8)` show?
2. What does `print(not 10 == 10)` show?
3. The user types blue. `if c == "red" or "green"` prints Stop, else prints Go. What do you see?

Answers: 1) False. 2) False. 3) Stop: the text "green" always counts as True.
