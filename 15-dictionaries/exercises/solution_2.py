word = input("Word: ").strip().lower()
counts = {}

for letter in word:
    counts[letter] = counts.get(letter, 0) + 1

for letter in sorted(counts):
    print(f"{letter}: {counts[letter]}")
