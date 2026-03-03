# === Завдання 3 === Квадратне рівняння

a = float(input("Введи a: "))
b = float(input("Введи b: "))
c = float(input("Введи c: "))

discriminant = b**2 - 4*a*c

if a == 0:
    print("Це не квадратне рівняння (a=0)")
elif discriminant < 0:
    print("Коренів немає (дискримінант < 0)")
elif discriminant == 0:
    x = -b / (2*a)
    print(f"Один корінь: x = {x:.4f}")
else:
    sqrt_d = discriminant ** 0.5
    x1 = (-b + sqrt_d) / (2*a)
    x2 = (-b - sqrt_d) / (2*a)
    print(f"Корені: x1 = {x1:.4f}, x2 = {x2:.4f}")