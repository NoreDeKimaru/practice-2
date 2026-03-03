# === Завдання 2 ===
import tkinter as tk

def greet():
    label.config(text="Вітаю, користувач!")

def clear():
    label.config(text="")

root = tk.Tk()
root.title("Привітання")
root.geometry("400x300")

label = tk.Label(root, text="", font=("Arial", 16))
label.pack(pady=60)

btn_greet = tk.Button(root, text="Привітати", command=greet)
btn_clear = tk.Button(root, text="Очистити", command=clear)
btn_exit  = tk.Button(root, text="Вийти", command=root.destroy)

btn_greet.pack(pady=10)
btn_clear.pack(pady=10)
btn_exit.pack(pady=10)

root.mainloop()