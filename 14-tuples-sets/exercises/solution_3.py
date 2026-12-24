first = set()
for film in input("Your films: ").split(","):
    first.add(film.strip().lower())

second = set()
for film in input("Your friend's films: ").split(","):
    second.add(film.strip().lower())

print("Both:", ", ".join(sorted(first & second)))
print("Only the first:", ", ".join(sorted(first - second)))
