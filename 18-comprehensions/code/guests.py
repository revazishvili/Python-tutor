names = ["  anna", "BEN ", "", " cArLa "]

clean = [name.strip().title() for name in names if name]

print(clean)
