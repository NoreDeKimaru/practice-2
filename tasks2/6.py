# === Завдання 6 + 7 ===

class Animal:
    def sound(self):
        return "..."


class Dog(Animal):
    def sound(self):
        return "Гав-гав!"


class Cat(Animal):
    def sound(self):
        return "Мяууу"


class Cow(Animal):
    def sound(self):
        return "Мууууу"


zoo = [
    Dog(),
    Cat(),
    Cow(),
    Animal(),
    Dog(),
]

print("=== Зоопарк говорить ===")
for animal in zoo:
    print(f"{animal.__class__.__name__:<6} каже: {animal.sound()}")