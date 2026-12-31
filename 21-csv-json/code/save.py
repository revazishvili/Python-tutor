import csv

people = [
    ["Zoe King", "555-0104"],
    ["Smith, Anna", "555-0101"],
]

with open("people.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "phone"])
    writer.writerows(people)
