def ask_number(question):
    while True:
        try:
            return float(input(question))
        except ValueError:
            print("Please type a number.")

if __name__ == "__main__":
    print("Testing:", ask_number("Test: "))
