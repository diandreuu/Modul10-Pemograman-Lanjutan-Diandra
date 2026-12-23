class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def __str__(self):
        return f'Rectangle with length {self.length} and width {self.width}'
    def __repr__(self):
        return f'Rectangle(length={self.length}, width={self.width})'
    def __eq__(self, other):
        return self.length == other.length and self.width == other.width
    def __add__(self, other):
        return Rectangle(self.length + other.length, self.width + other.width)
    def __mul__(self, scalar):
        return Rectangle(self.length * scalar, self.width * scalar)

# Membuat objek Rectangle
rect1 = Rectangle(5, 3)
rect2 = Rectangle(2, 4)
# Menampilkan string dan representasi objek
print(str(rect1))  # Output: Rectangle with length 5 and width 3
print(repr(rect1)) # Output: Rectangle(length=5, width=3)
# Membandingkan dua Rectangle
print(rect1 == rect2)  # Output: False
# Menambah dua Rectangle
rect3 = rect1 + rect2
print(repr(rect3))  # Output: Rectangle(length=7, width=7)
# Mengalikan Rectangle dengan skalar
rect4 = rect1 * 2
print(repr(rect4))  # Output: Rectangle(length=10, width=6)
