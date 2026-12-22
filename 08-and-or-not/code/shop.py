total = float(input("Total: "))
member = input("Member? ").lower() == "yes"
abroad = input("Abroad? ").lower() == "yes"

if (member or total >= 50) and not abroad:
    print("Free delivery!")
else:
    print("Delivery: 5 dollars")
