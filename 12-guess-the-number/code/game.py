import random

secret = random.randint(1, 100)
tries = 0

while True:
    guess = int(input("Your guess: "))
    if guess < 1 or guess > 100:
        print("From 1 to 100, please.")
        continue
    tries += 1
    if guess < secret:
        print("Higher!")
    elif guess > secret:
        print("Lower!")
    else:
        break

print(f"Yes! You got it in {tries} tries.")
if tries <= 4:
    print("Wow, that was lucky!")
elif tries <= 7:
    print("Great, you know the trick!")
else:
    print("There is a better way to play.")
