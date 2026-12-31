from pathlib import Path

FILE = "todo.txt"


def load():
    if not Path(FILE).exists():
        return []
    with open(FILE) as file:
        return [line.strip() for line in file]


def save(tasks):
    with open(FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")


tasks = load()

while True:
    command = input("add, done, list or quit? ").strip().lower()
    if command == "quit":
        break
    elif command == "add":
        task = input("Task: ").strip()
        if task:
            tasks.append(task)
            save(tasks)
    elif command == "done":
        task = input("Which one? ").strip()
        if task in tasks:
            tasks.remove(task)
            save(tasks)
        else:
            print("That is not on the list.")
    elif command == "list":
        for number, task in enumerate(tasks, 1):
            print(f"{number}. {task}")
    else:
        print("I don't know that.")
