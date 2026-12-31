contacts = {
    "Anna Bell": "555-0101",
    "Ben Fox": "555-0102",
}

def show(people):
    for name in sorted(people):
        print(f"{name:<14}{people[name]:>10}")

def list_all():
    show(contacts)

def add():
    name = input("Name: ").strip().title()
    if name in contacts:
        answer = input(f"{name} is already there. Change it? ")
        if answer.strip().lower() != "yes":
            return
    phone = input("Phone: ").strip()
    contacts[name] = phone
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

def count():
    print(f"{len(contacts)} contacts")

actions = {
    "count": count,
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
        print("Try: list, count, find, add, delete, quit")

print("Bye!")
