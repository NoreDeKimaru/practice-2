# === Завдання 4 ===

class Car:
    def __init__(self, brand, year, mileage=0):
        self.brand = brand
        self.year = year
        self.mileage = mileage
    
    def drive(self, km):
        if km > 0:
            self.mileage += km
            print(f"Проїхали {km} км. Пробіг тепер: {self.mileage} км")
        else:
            print("Кілометри мають бути > 0")
    
    def info(self):
        return f"{self.brand}, {self.year} р.в., пробіг {self.mileage} км"
    
    def __str__(self):
        return self.info()


car1 = Car("Toyota Corolla", 2019, 124300)
print(car1)
car1.drive(250)
print(car1)
car1.drive(-50)     # не спрацює