height = int(input("Height in cm: "))
adult = input("With an adult? ").lower() == "yes"

if height >= 140:
    print("Welcome! You can ride alone.")
elif height >= 120 and adult:
    print("Welcome! Stay together.")
else:
    print("Sorry, not today.")
