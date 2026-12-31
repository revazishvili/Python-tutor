with open("people.txt") as file:
    for line in file:
        name, phone = line.strip().split(",")
        print(name, phone)
