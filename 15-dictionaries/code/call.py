phones = {
    "mom": "555-0101",
    "pizza": "555-0102",
    "anna": "555-0103",
}

for name in sorted(phones):
    print(f"{name}: {phones[name]}")

print("Calling mom:", phones["mom"])
