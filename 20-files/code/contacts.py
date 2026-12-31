from pathlib import Path

FILE = "contacts.txt"

def save(contacts):
    with open(FILE, "w") as file:
        for name, phone in contacts.items():
            file.write(f"{name},{phone}\n")

def load():
    contacts = {}
    if Path(FILE).exists():
        with open(FILE) as file:
            for line in file:
                name, phone = line.strip().split(",")
                contacts[name] = phone
    return contacts

contacts = load()
name = input("Name: ").strip().title()
if name:
    contacts[name] = input("Phone: ").strip()
    save(contacts)
for name, phone in contacts.items():
    print(f"{name:<14}{phone:>10}")
