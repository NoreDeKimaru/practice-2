# === Завдання 4 ===

import math

v = float(input("Початкова швидкість (м/с): "))
theta_deg = float(input("Кут вильоту (градуси): "))

theta = math.radians(theta_deg)   
g = 9.81

range_flight = (v**2 * math.sin(2*theta)) / g
max_height = (v**2 * (math.sin(theta)**2)) / (2*g)

print(f"\nДальність польоту: {range_flight:.2f} м")
print(f"Максимальна висота: {max_height:.2f} м")

t_flight = 2 * v * math.sin(theta) / g
print(f"Час польоту: {t_flight:.2f} с\n")

print("Висота кожну секунду:")
t = 0
while t <= t_flight + 0.01:           
    h = v * math.sin(theta) * t - 0.5 * g * t**2
    if h < 0:
        h = 0
    print(f"t = {t:.0f} с  →  висота = {h:.2f} м")
    t += 1