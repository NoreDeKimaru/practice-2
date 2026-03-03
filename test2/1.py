# === Завдання 1 === Площа фігур — два підходи

import math

# ────────────── Процедурний стиль ──────────────
def area_rectangle(a, b):
    return a * b

def area_circle(r):
    return math.pi * r * r


print("Процедурний стиль:")
print("Прямокутник 5×3 →", area_rectangle(5, 3))
print("Коло r=4.5   →", round(area_circle(4.5), 2))


# ────────────── Об'єктно-орієнтований стиль ──────────────
class Rectangle:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    
    def area(self):
        return self.a * self.b


class Circle:
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius ** 2


print("\nООП стиль:")
rect = Rectangle(5, 3)
print("Прямокутник 5×3 →", rect.area())

circ = Circle(4.5)
print("Коло r=4.5   →", round(circ.area(), 2))