# Exercises: episode 19

The finished app from the video is `code/contacts.py`. The solutions below are complete programs, so you can run them.

## 1. Count
Add a new command `count`. It shows how many contacts there are.

Test: right after the start it shows `2 contacts`

## 2. Search in the numbers, too
Change `find`, so that it also looks into the phone numbers.

Test: `0102` finds Ben Fox

## 3. Challenge: e-mail
Every contact gets a phone number and an e-mail address. Show both in the list.

Tip: the value can be a dictionary: `contacts[name] = {"phone": phone, "email": email}`

## Mini quiz
1. Which part of CRUD is `del contacts["Ben Fox"]`?
2. `actions = {"x": hello}`. What does the line `actions["x"]` do?

Answers: 1) Delete. 2) Nothing. Only `actions["x"]()` with brackets starts the function.
