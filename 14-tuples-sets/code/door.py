invited = {"anna", "ben", "carla", "david"}
inside = set()

while True:
    name = input("Name: ").strip().lower()
    if name == "":
        break
    if name not in invited:
        print("Sorry, you are not on the list.")
    elif name in inside:
        print("You are already inside!")
    else:
        inside.add(name)
        print("Welcome!")

missing = invited - inside
print("Missing:", ", ".join(sorted(missing)))
