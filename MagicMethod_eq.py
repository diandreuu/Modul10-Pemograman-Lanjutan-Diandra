class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __eq__(self, other):
        return self.name == other.name and self.age == other.age

# Membuat objek Person
person1 = Person("Adi", 35)
person2 = Person("Adi", 35)
person3 = Person("Debian", 25)
print(person1 == person2)  # Output: True
print(person1 == person3)  # Output: False
