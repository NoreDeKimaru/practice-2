# === Завдання 7 ===
# ------------------ logic.py ------------------
def add_numbers(a, b):
    try:
        return float(a) + float(b)
    except:
        return None

def multiply_numbers(a, b):
    try:
        return float(a) * float(b)
    except:
        return None

# ------------------ ui.py ------------------
import tkinter as tk
from tkinter import messagebox
from logic import add_numbers, multiply_numbers

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Розділена програма")
        self.root.geometry("400x300")

        tk.Label(root, text="Число 1:").grid(row=0, column=0, padx=10, pady=10)
        self.e1 = tk.Entry(root)
        self.e1.grid(row=0, column=1, pady=10)

        tk.Label(root, text="Число 2:").grid(row=1, column=0, padx=10, pady=10)
        self.e2 = tk.Entry(root)
        self.e2.grid(row=1, column=1, pady=10)

        tk.Button(root, text="Додати", command=self.do_add).grid(row=2, column=0, pady=20)
        tk.Button(root, text="Помножити", command=self.do_mul).grid(row=2, column=1, pady=20)

        self.result_label = tk.Label(root, text="Результат: ", font=("Arial", 12))
        self.result_label.grid(row=3, column=0, columnspan=2, pady=30)

    def do_add(self):
        res = add_numbers(self.e1.get(), self.e2.get())
        self.show_result(res, "Додавання")

    def do_mul(self):
        res = multiply_numbers(self.e1.get(), self.e2.get())
        self.show_result(res, "Множення")

    def show_result(self, value, operation):
        if value is None:
            messagebox.showerror("Помилка", "Введіть числа")
        else:
            self.result_label.config(text=f"Результат {operation}: {value}")

# ------------------ main.py ------------------
import tkinter as tk
from ui import MainWindow

if __name__ == "__main__":
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()