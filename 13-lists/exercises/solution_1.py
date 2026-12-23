numbers = []

for i in range(1, 6):
    numbers.append(float(input(f"Number {i}: ")))

print(f"Biggest: {max(numbers)}")
print(f"Average: {sum(numbers) / len(numbers)}")
