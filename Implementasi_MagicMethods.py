class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)
    def __len__(self):
        return int((self.x**2 + self.y**2)**0.5)

# Membuat dua objek Vector
v1 = Vector(3, 4)
v2 = Vector(1, 2)
# Menambahkan dua vektor
v3 = v1 + v2
# Mengalikan vektor dengan skalar
v4 = v1 * 3
# Mendapatkan panjang vektor
length_v1 = len(v1)

print(v3)          # Output: Vector(4, 6)
print(v4)          # Output: Vector(9, 12)
print(length_v1)   # Output: 5
