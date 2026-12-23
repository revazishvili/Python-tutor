import random

level = input("Easy or hard? ").strip().lower()
if level == "hard":
    top = 1000
else:
    top = 10

secret = random.randint(1, top)
tries = 0

while True:
    guess = int(input(f"Your guess (1 to {top}): "))
    tries += 1
    if guess < secret:
        print("Higher!")
    elif guess > secret:
        print("Lower!")
    else:
        break

print(f"Yes! You got it in {tries} tries.")
