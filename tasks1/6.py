# === Завдання 6 ===

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

num = int(input("Введи число для факторіала: "))
print(f"{num}! = {factorial(num)}")

print("Часова складність: O(n)")
print("Просторова складність: O(n) — через стек рекурсії")