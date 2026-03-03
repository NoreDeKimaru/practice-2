# === Завдання 3 ===
import tkinter as tk
from tkinter import ttk

def save_data():
    name = entry_name.get()
    gender = var_gender.get()
    agree = var_agree.get()
    
    result = f"Ім'я: {name}\nСтать: {gender}\nПогодження: {'Так' if agree else 'Ні'}"
    label_result.config(text=result)

root = tk.Tk()
root.title("Анкета користувача")
root.geometry("450x350")

tk.Label(root, text="Ім'я:").grid(row=0, column=0, padx=10, pady=10, sticky="e")
entry_name = tk.Entry(root, width=30)
entry_name.grid(row=0, column=1, pady=10)

tk.Label(root, text="Стать:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
var_gender = tk.StringVar(value="Чоловіча")
tk.Radiobutton(root, text="Чоловіча", variable=var_gender, value="Чоловіча").grid(row=1, column=1, sticky="w")
tk.Radiobutton(root, text="Жіноча",   variable=var_gender, value="Жіноча"  ).grid(row=2, column=1, sticky="w")

var_agree = tk.BooleanVar()
tk.Checkbutton(root, text="Погоджуюсь із умовами", variable=var_agree).grid(row=3, column=0, columnspan=2, pady=15)

btn_save = tk.Button(root, text="Зберегти", command=save_data)
btn_save.grid(row=4, column=0, columnspan=2, pady=20)

label_result = tk.Label(root, text="", justify="left", font=("Arial", 11))
label_result.grid(row=5, column=0, columnspan=2, padx=20, pady=10, sticky="w")

root.mainloop()