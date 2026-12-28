capitals = {
    "japan": "Tokyo",
    "france": "Paris",
    "georgia": "Tbilisi",
    "egypt": "Cairo",
    "brazil": "Brasilia",
}

country = input("Country: ").strip().lower()
print(capitals.get(country, "I don't know that one."))
