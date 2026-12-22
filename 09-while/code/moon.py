paper = 0.1  # mm
folds = 0

while paper < 384_400_000_000:
    paper *= 2
    folds += 1

print(folds)
