temperature = float(input("Temperature (Celsius): ").replace(",", "."))

if temperature < 5:
    print("Take a warm coat.")
elif temperature < 18:
    print("Take a jacket.")
elif temperature < 28:
    print("A T-shirt is fine.")
else:
    print("It is hot. Drink water.")
