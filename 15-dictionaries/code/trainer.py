words = {"dog": "perro", "house": "casa", "water": "agua"}
wrong = {}

for word, answer in words.items():
    guess = input(f"{word}: ").strip().lower()
    if guess == answer:
        print("Correct!")
    else:
        print(f"No, it is {answer}.")
        wrong[word] = answer

print(f"{len(words) - len(wrong)} of {len(words)} correct")
if wrong:
    print("Practice again:", ", ".join(wrong))
