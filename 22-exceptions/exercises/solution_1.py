try:
    a = float(input("First number: "))
    b = float(input("Second number: "))
    print(a / b)
except ValueError:
    print("Please type numbers.")
except ZeroDivisionError:
    print("You can't divide by zero.")
