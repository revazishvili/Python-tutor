from math import ceil
from helpers import ask_number

area = ask_number("Square meters: ")
print("Cans:", ceil(area / 12))
