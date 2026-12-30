def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]


for word in ["Racecar", "level", "Python"]:
    print(word, is_palindrome(word))
