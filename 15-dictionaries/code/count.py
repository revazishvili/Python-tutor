text = "the cat and the dog and the bird"

counts = {}

for word in text.split():
    counts[word] = counts.get(word, 0) + 1

print(counts)
print("Most common:", max(counts, key=counts.get))

for word in sorted(counts, key=counts.get, reverse=True):
    print(word, counts[word])
