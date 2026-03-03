# === Завдання 1 ===
import tkinter as tk

root = tk.Tk()
root.title("Перша програма")
root.geometry("1024x768")
root.resizable(False, False)

label = tk.Label(root, text="Hello, world!", font=("Arial", 24))
label.pack(expand=True)

btn = tk.Button(root, text="Закрити", font=("Arial", 14), command=root.destroy)
btn.pack(pady=40)

root.mainloop()