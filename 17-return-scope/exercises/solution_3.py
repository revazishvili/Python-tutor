def strength(password):
    has_digit = False
    has_capital = False
    for letter in password:
        if letter.isdigit():
            has_digit = True
        if letter.isupper():
            has_capital = True

    points = 0
    if len(password) >= 12:
        points += 1
    if has_digit:
        points += 1
    if has_capital:
        points += 1

    if points == 3:
        return "strong"
    if points == 2:
        return "ok"
    return "weak"


for password in ["hello", "Hello2027", "PurpleTiger2027"]:
    print(password, "is", strength(password))
