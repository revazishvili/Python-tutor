import random

secret = random.randint(1, 100)
tries = 0

while tries < 7:
    guess = int(input("Your guess: "))
    tries += 1
    if guess < secret:
        print("Higher!")
    elif guess > secret:
        print("Lower!")
    else:
        break

if guess == secret:
    print(f"Yes! You got it in {tries} tries.")
else:
    print(f"Game over. It was {secret}.")
