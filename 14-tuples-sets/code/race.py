import time

numbers = list(range(20000))
fast = set(numbers)

start = time.time()
for n in numbers:
    n in numbers
print(f"list: {time.time() - start:.4f} seconds")

start = time.time()
for n in numbers:
    n in fast
print(f"set:  {time.time() - start:.4f} seconds")
