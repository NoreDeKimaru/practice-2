# === Завдання 8 ===

import pandas as pd

students = []
n = int(input("Скільки студентів? "))

for _ in range(n):
    first = input("Ім'я: ")
    last = input("Прізвище: ")
    grades = [int(input(f"Оцінка {i+1}: ")) for i in range(5)]
    students.append([first, last] + grades)

df = pd.DataFrame(students, columns=["Ім'я", "Прізвище", "Д1", "Д2", "Д3", "Д4", "Д5"])

df["Середній бал"] = df.iloc[:, 2:7].mean(axis=1)

subject_avgs = df.iloc[:, 2:7].mean()
print("\nСередній бал групи по дисциплінах:")
print(subject_avgs.round(2))

df.to_csv("students.csv", index=False, encoding="utf-8")
print("\nДані збережено у файл students.csv !")
print(df)  