from datetime import date


def ask_date():
    while True:
        text = input("Date, like 2027-03-15: ").strip()
        try:
            return date.fromisoformat(text)
        except ValueError as error:
            print("That is not a real date:", error)


day = ask_date()
print("Thank you:", day.strftime("%A, %d %B %Y"))
