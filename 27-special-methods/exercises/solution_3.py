class Time:
    def __init__(self, hours, minutes):
        self.minutes = hours * 60 + minutes

    def __str__(self):
        hours, minutes = divmod(self.minutes, 60)
        return f"{hours}:{minutes:02}"

    def __repr__(self):
        hours, minutes = divmod(self.minutes, 60)
        return f"Time({hours}, {minutes})"

    def __add__(self, other):
        return Time(0, self.minutes + other.minutes)

    def __eq__(self, other):
        if not isinstance(other, Time):
            return False
        return self.minutes == other.minutes

    def __lt__(self, other):
        return self.minutes < other.minutes


film = Time(1, 50)
break_time = Time(0, 30)
print(film + break_time)
print(Time(0, 90) == Time(1, 30))
print(sorted([film, break_time, Time(1, 5)]))
