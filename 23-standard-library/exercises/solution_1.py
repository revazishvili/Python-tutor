from datetime import date


def in_year(birthday, year):
    try:
        return birthday.replace(year=year)
    except ValueError:               # 29 February in a normal year
        return date(year, 3, 1)


birthday = date.fromisoformat(input("Birthday, like 1998-04-12: ").strip())
today = date.today()

following = in_year(birthday, today.year)
if following < today:
    following = in_year(birthday, today.year + 1)

print(f"{(following - today).days} days until your birthday")
