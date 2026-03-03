# === Завдання 5 === Бульбашкове сортування (довжина не фіксована)

n = int(input("Скільки чисел будеш вводити? "))

arr = []
for i in range(n):
    num = int(input(f"Число {i+1}: "))
    arr.append(num)

# Бульбашка
for i in range(len(arr)):
    for j in range(len(arr) - 1 - i):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]   # swap

print("Відсортований масив:", arr)