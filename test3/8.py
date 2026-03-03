# === Завдання 8 ===
import tkinter as tk
from tkinter import ttk, colorchooser, filedialog
import os

current_color = "black"
draw_mode = "line"      # або "circle"

def choose_color():
    global current_color
    c = colorchooser.askcolor(title="Колір малювання")[1]
    if c:
        current_color = c

def set_mode(mode):
    global draw_mode
    draw_mode = mode

def clear_canvas():
    canvas.delete("all")

def save_ps():
    path = filedialog.asksaveasfilename(defaultextension=".ps", filetypes=[("PostScript", "*.ps")])
    if path:
        try:
            canvas.postscript(file=path, colormode="color")
            tk.messagebox.showinfo("Збережено", "Зображення збережено у .ps форматі")
        except Exception as e:
            tk.messagebox.showerror("Помилка", f"Не вдалося зберегти\n{e}")

def start_draw(event):
    global start_x, start_y
    start_x, start_y = event.x, event.y

def draw(event):
    global start_x, start_y
    x, y = event.x, event.y
    
    if draw_mode == "line":
        canvas.create_line(start_x, start_y, x, y, fill=current_color, width=3)
        start_x, start_y = x, y
    elif draw_mode == "circle":
        r = 20
        canvas.create_oval(x-r, y-r, x+r, y+r, outline=current_color, width=3)

root = tk.Tk()
root.title("Графіка")
root.geometry("700x550")

toolbar = tk.Frame(root)
toolbar.pack(fill="x", pady=5)

tk.Button(toolbar, text="Колір", command=choose_color).pack(side="left", padx=5)
tk.Button(toolbar, text="Лінія",  command=lambda: set_mode("line")).pack(side="left", padx=5)
tk.Button(toolbar, text="Коло",   command=lambda: set_mode("circle")).pack(side="left", padx=5)
tk.Button(toolbar, text="Очистити", command=clear_canvas).pack(side="left", padx=5)
tk.Button(toolbar, text="Зберегти .ps", command=save_ps).pack(side="left", padx=5)

canvas = tk.Canvas(root, width=600, height=400, bg="white", highlightthickness=1, relief="ridge")
canvas.pack(pady=10)

start_x = start_y = 0
canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)

root.mainloop()