import json

try:
    with open("settings.json") as file:
        settings = json.load(file)
except FileNotFoundError:
    settings = {"volume": 5}
except json.JSONDecodeError as error:
    print("Broken file:", error)
    settings = {"volume": 5}

print(settings)
