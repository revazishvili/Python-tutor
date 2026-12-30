def ask_number(question, low, high):
    while True:
        text = input(question)
        if text.isdigit() and low <= int(text) <= high:
            return int(text)
        print(f"A number from {low} to {high}, please.")

def ticket(age):
    if age < 12:
        return 5
    return 10

total = 0
for i in range(ask_number("How many people? ", 1, 10)):
    total += ticket(ask_number("Age: ", 0, 120))

print(f"Total: {total} dollars")
