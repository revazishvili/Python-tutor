with open("diary.txt") as file:
    text = file.read()

print(len(text.split()), "words")
