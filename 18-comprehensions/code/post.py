def line(label, value):
    print(f"{label:<12}{value:>6}")

post = input("Post: ")
words = [w.strip(".,!?").lower() for w in post.split()]
tags = [word for word in words if word.startswith("#")]
long_words = [word for word in words if len(word) > 7]

line("Words", len(words))
line("Different", len(set(words)))
line("Long words", len(long_words))
print("Tags:", ", ".join(tags))
print("Longest:", max(words, key=len))
