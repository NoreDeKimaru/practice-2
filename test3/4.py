# === Завдання 4 ===
import tkinter as tk
from tkinter import messagebox

def calculate(op):
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        
        if op == "+": res = a + b
        elif op == "-": res = a - b
        elif op == "*": res = a * b
        elif op == "/":
            if b == 0:
                messagebox.showerror("Помилка", "Ділення на нуль!")
                return
            res = a / b
        
        label_result.config(text=f"Результат: {res:.4f}")
    except ValueError:
        messagebox.showerror("Помилка", "Введіть коректні числа")

root = tk.Tk()
root.title("Калькулятор")
root.geometry("320x220")

entry_a = tk.Entry(root, width=12, font=("Arial", 14))
entry_b = tk.Entry(root, width=12, font=("Arial", 14))
entry_a.grid(row=0, column=0, padx=10, pady=10, columnspan=2)
entry_b.grid(row=1, column=0, padx=10, pady=10, columnspan=2)

btn_plus  = tk.Button(root, text="+", width=5, command=lambda: calculate("+"))
btn_minus = tk.Button(root, text="-", width=5, command=lambda: calculate("-"))
btn_mul   = tk.Button(root, text="*", width=5, command=lambda: calculate("*"))
btn_div   = tk.Button(root, text="/", width=5, command=lambda: calculate("/"))

btn_plus.grid(row=2, column=0, padx=5, pady=5)
btn_minus.grid(row=2, column=1, padx=5, pady=5)
btn_mul.grid(row=3, column=0, padx=5, pady=5)
btn_div.grid(row=3, column=1, padx=5, pady=5)

label_result = tk.Label(root, text="Результат: ", font=("Arial", 12))
label_result.grid(row=4, column=0, columnspan=2, pady=15)

root.mainloop()