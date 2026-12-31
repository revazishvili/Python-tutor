contacts = {
    "Anna Bell": {"phone": "555-0101", "email": "anna@example.com"},
    "Ben Fox": {"phone": "555-0102", "email": "ben@example.com"},
}

def show(people):
    for name in sorted(people):
        person = people[name]
        print(f"{name:<14}{person['phone']:<11}{person['email']}")

def list_all():
    show(contacts)

def add():
    name = input("Name: ").strip().title()
    if name in contacts:
        answer = input(f"{name} is already there. Change it? ")
        if answer.strip().lower() != "yes":
            return
    phone = input("Phone: ").strip()
    email = input("E-mail: ").strip()
    contacts[name] = {"phone": phone, "email": email}
    print("Saved.")

def find():
    text = input("Search: ").strip().lower()
    found = {
        n: p for n, p in contacts.items()
        if text in n.lower()
    }
    if found:
        show(found)
    else:
        print("Nobody found.")

def delete():
    name = input("Name: ").strip().title()
    if name in contacts:
        del contacts[name]
        print("Deleted.")
    else:
        print("Nobody found.")

actions = {
    "list": list_all,
    "find": find,
    "add": add,
    "delete": delete,
}

while True:
    choice = input("Command: ").strip().lower()
    if choice == "quit":
        break
    elif choice in actions:
        actions[choice]()
    else:
        print("Try: list, find, add, delete, quit")

print("Bye!")
