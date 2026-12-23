class Time:
    def __init__(self, hours, minutes, seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds

    def __str__(self):
        return f'{self.hours:02}:{self.minutes:02}:{self.seconds:02}'

    def __repr__(self):
        return f'Time(hours={self.hours}, minutes={self.minutes}, seconds={self.seconds})'

    def __eq__(self, other):
        return (self.hours == other.hours and
                self.minutes == other.minutes and
                self.seconds == other.seconds)

    def __add__(self, other):
        total_seconds = self.seconds + other.seconds
        total_minutes = self.minutes + other.minutes + total_seconds // 60
        total_hours = self.hours + other.hours + total_minutes // 60

        return Time(total_hours % 24, total_minutes % 60, total_seconds % 60)

# Membuat objek Time
time1 = Time(10, 45, 30)
time2 = Time(2, 30, 40)

# Menampilkan string dan representasi resmi objek
print(str(time1))  # Output: 10:45:30
print(repr(time1)) # Output: Time(hours=10, minutes=45, seconds=30)

# Membandingkan dua Time
print(time1 == time2)  # Output: False

# Menambahkan dua Time
time3 = time1 + time2
print(str(time3))  # Output: 13:16:10
