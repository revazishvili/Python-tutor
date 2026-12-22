temperature = float(input("Temperature (Celsius): ").replace(",", "."))
raining = input("Is it raining? ").strip().lower() == "yes"

if temperature > 24 and not raining:
    print("Go to the beach!")
else:
    print("Maybe another day.")
