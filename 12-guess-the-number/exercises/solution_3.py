print("Think of a number from 1 to 100.")
low = 1
high = 100
tries = 0

while True:
    guess = (low + high) // 2
    tries += 1
    answer = input(f"Is it {guess}? (h, l or y) ").strip().lower()
    if answer == "h":
        low = guess + 1
    elif answer == "l":
        high = guess - 1
    else:
        print(f"I found it in {tries} guesses!")
        break
