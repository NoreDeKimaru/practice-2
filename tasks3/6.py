# === Завдання 6 ===
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

current_file = None

def open_file():
    global current_file
    path = filedialog.askopenfilename(filetypes=[("Текстові файли", "*.txt"), ("Всі файли", "*.*")])
    if path:
        try:
            with open(path, "r", encoding="utf-8") as f:
                text.delete("1.0", tk.END)
                text.insert(tk.END, f.read())
            current_file = path
            root.title(f"Блокнот - {os.path.basename(path)}")
        except Exception as e:
            messagebox.showerror("Помилка", f"Не вдалося відкрити файл\n{e}")

def save_file():
    global current_file
    if not current_file:
        save_as_file()
        return
    
    try:
        with open(current_file, "w", encoding="utf-8") as f:
            f.write(text.get("1.0", tk.END).rstrip())
        messagebox.showinfo("Збережено", "Файл успішно збережено")
    except Exception as e:
        messagebox.showerror("Помилка", f"Не вдалося зберегти\n{e}")

def save_as_file():
    global current_file
    path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Текстові файли", "*.txt")])
    if path:
        current_file = path
        root.title(f"Блокнот - {os.path.basename(path)}")
        save_file()

def on_closing():
    if text.edit_modified():
        if messagebox.askyesnocancel("Зберегти?", "Текст змінено. Зберегти перед виходом?"):
            save_file()
            root.destroy()
        elif messagebox.askyesno("Вихід", "Вийти без збереження?"):
            root.destroy()
    else:
        root.destroy()

root = tk.Tk()
root.title("Блокнот")
root.geometry("800x600")

menubar = tk.Menu(root)
filemenu = tk.Menu(menubar, tearoff=0)
filemenu.add_command(label="Відкрити", command=open_file)
filemenu.add_command(label="Зберегти", command=save_file)
filemenu.add_command(label="Зберегти як...", command=save_as_file)
filemenu.add_separator()
filemenu.add_command(label="Вийти", command=on_closing)
menubar.add_cascade(label="Файл", menu=filemenu)
root.config(menu=menubar)

text = tk.Text(root, wrap="word", undo=True)
text.pack(fill="both", expand=True, padx=5, pady=5)

scroll = ttk.Scrollbar(root, command=text.yview)
text.configure(yscrollcommand=scroll.set)
scroll.pack(side="right", fill="y")

text.edit_modified(False)
root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()