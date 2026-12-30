def username(name):
    parts = []
    for part in name.lower().split():
        parts.append("".join(letter for letter in part if letter.isalnum()))
    return ".".join(parts)


for name in ["  Maya O'Neil ", "Ben Smith 2"]:
    print(username(name))
