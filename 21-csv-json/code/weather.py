import json

with open("weather.json") as file:
    data = json.load(file)

print(data["city"], data["now"]["temp"])

highs = {day["day"]: day["high"] for day in data["days"]}
print("Warmest:", max(highs, key=highs.get))
