import json
from pathlib import Path

FILE = "contacts.json"

contacts = {}
if Path(FILE).exists():
    with open(FILE) as file:
        contacts = json.load(file)

name = input("Name: ").strip().title()
if name:
    phone = input("Phone: ").strip()
    email = input("E-mail: ").strip()
    contacts[name] = {"phone": phone, "email": email}
    with open(FILE, "w") as file:
        json.dump(contacts, file, indent=2)

for name, person in contacts.items():
    print(f"{name:<14}{person['phone']:<12}{person['email']}")
