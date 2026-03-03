# === Завдання 8 === Абстрактний клас

from abc import ABC, abstractmethod
import math


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, r):
        self.r = r
    
    def area(self):
        return math.pi * self.r ** 2


class Rectangle(Shape):
    def __init__(self, a, b):
        self.a = a
        self.b = b
    
    def area(self):
        return self.a * self.b


figures = [
    Circle(5),
    Rectangle(4, 7),
    Circle(2.5)
]

for f in figures:
    print(f"{f.__class__.__name__} площа = {f.area():.2f}")