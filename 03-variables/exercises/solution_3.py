a = 1
b = 2

old_a = a  # a third name remembers the value
a = b
b = old_a
print(a, b)

# Python also has a short way:
a, b = b, a
print(a, b)
