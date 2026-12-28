def bar(name, votes):
    print(name.ljust(8) + "#" * votes)


results = {"pizza": 7, "sushi": 4, "salad": 2}

for name, votes in results.items():
    bar(name, votes)
