class Dog:
    def __init__(self, name, age):
        self.name = name  # атрибут объекта
        self.age = age

d1 = Dog("Bobik", 3)
d2 = Dog("Rex", 5)

print(d1.name, d1.age)  # Bobik 3
print(d2.name, d2.age)  # Rex 5

class Dog1:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{self.name}: Гав!")

d = Dog1("Rex")
d.bark()  # Rex: Гав!