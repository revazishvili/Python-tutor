best = 420

with open("best.txt", "w") as file:
    file.write(str(best))

with open("best.txt") as file:
    best = int(file.read())
print(best + 10)
