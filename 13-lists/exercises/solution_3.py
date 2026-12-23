import random

names = []

while True:
    name = input("Name: ").strip()
    if name == "":
        break
    names.append(name)

if len(names) < 2:
    print("I need at least two names.")
else:
    first = random.choice(names)
    names.remove(first)
    second = random.choice(names)
    print(f"First prize: {first}")
    print(f"Second prize: {second}")
