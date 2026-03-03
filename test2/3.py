# === Завдання 3 ===

students_grades = {}

n = int(input("Скільки студентів? "))

for _ in range(n):
    name = input("Прізвище та ім'я: ").strip()
    grades = []
    while True:
        inp = input("Оцінка (або Enter для завершення): ").strip()
        if not inp:
            break
        try:
            g = int(inp)
            if 0 <= g <= 100:
                grades.append(g)
            else:
                print("Оцінка має бути від 0 до 100")
        except ValueError:
            print("Введіть число")
    
    if grades:
        students_grades[name] = grades
    else:
        print(f"Для {name} не введено жодної оцінки → пропускаємо")

# Обчислення результатів
print("\nРезультати:")
for name, grades in students_grades.items():
    avg = sum(grades) / len(grades)
    unique = sorted(set(grades))
    print(f"{name:.<24} середній = {avg:5.2f}   унікальні = {unique}")