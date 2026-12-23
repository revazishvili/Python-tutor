worst = 0

for secret in range(1, 101):
    low = 1
    high = 100
    tries = 0
    while True:
        guess = (low + high) // 2
        tries += 1
        if guess < secret:
            low = guess + 1
        elif guess > secret:
            high = guess - 1
        else:
            break
    if tries > worst:
        worst = tries

print(worst)
