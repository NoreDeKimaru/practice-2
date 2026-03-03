# === Завдання 5 ===
import tkinter as tk
from tkinter import ttk, colorchooser
import json
import os

CONFIG_FILE = "settings.json"

def load_color():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data.get("bg_color", "#ffffff")
        except:
            pass
    return "#ffffff"

def save_color(color):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump({"bg_color": color}, f)

def change_color():
    color = colorchooser.askcolor(title="Виберіть колір фону")[1]
    if color:
        root.configure(bg=color)
        notebook.configure(style="Custom.TNotebook")
        style.configure("Custom.TNotebook", background=color)
        save_color(color)

root = tk.Tk()
root.title("Програма з вкладками")
root.geometry("600x500")
root.configure(bg=load_color())

style = ttk.Style()
style.theme_use("clam")
style.configure("Custom.TNotebook", background=load_color())

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

# Вкладка 1
tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="Головна")

tk.Label(tab1, text="Введіть дані:", font=("Arial", 12)).pack(pady=10)
entry = tk.Entry(tab1, width=40)
entry.pack(pady=5)
tk.Button(tab1, text="Показати", command=lambda: label_show.config(text=entry.get())).pack(pady=10)
label_show = tk.Label(tab1, text="", font=("Arial", 11))
label_show.pack(pady=20)

# Вкладка 2
tab2 = ttk.Frame(notebook)
notebook.add(tab2, text="Налаштування")

tk.Button(tab2, text="Вибрати колір фону", command=change_color).pack(pady=100)

# Вкладка 3
tab3 = ttk.Frame(notebook)
notebook.add(tab3, text="Про програму")

tk.Label(tab3, text="Програма створена\nІгорем\n2026", justify="center", font=("Arial", 14)).pack(pady=120)

root.mainloop()