class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f'{self.name}, {self.age} years old'

# Membuat objek Person
person1 = Person("Adi Muhamad", 35)

print(person1)  # Output: Adi Muhamad, 35 years old
