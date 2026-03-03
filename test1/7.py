# === Завдання 7 === Студенти без Pandas

students = []

n = int(input("Скільки студентів? "))

for _ in range(n):
    first = input("Ім'я: ")
    last = input("Прізвище: ")
    grades = []
    for i in range(5):
        g = int(input(f"Оцінка з дисципліни {i+1}: "))
        grades.append(g)
    students.append({"імя": first, "прізвище": last, "оцінки": grades})

# Таблиця середніх балів студентів
print("\n=== Таблиця студентів ===")
print("Прізвище Ім'я          | Середній бал")
print("-" * 40)
for s in students:
    avg = sum(s["оцінки"]) / 5
    print(f"{s['прізвище']:<10} {s['імя']:<10} | {avg:.2f}")

# Середній бал групи по кожній дисципліні
print("\n=== Середній бал групи по дисциплінах ===")
for subj in range(5):
    total = sum(student["оцінки"][subj] for student in students)
    avg = total / len(students)
    print(f"Дисципліна {subj+1}: {avg:.2f}")