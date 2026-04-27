import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import json
import os
from datetime import datetime

# Константы
HISTORY_FILE = 'password_history.json'
MIN_LENGTH = 6
MAX_LENGTH = 32

# Загрузка истории
def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r') as f:
            return json.load(f)
    return []

# Сохранение истории
def save_history(history):
    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f, indent=4)

# Генерация пароля
def generate_password(length, use_digits, use_letters, use_special):
    chars = ''
    if use_digits:
        chars += string.digits
    if use_letters:
        chars += string.ascii_letters
    if use_special:
        chars += '!@#$%^&*()_+-='
    if not chars:
        return ''
    return ''.join(random.choice(chars) for _ in range(length))

# Обработка генерации
def on_generate():
    length = password_length.get()
    if not (MIN_LENGTH <= length <= MAX_LENGTH):
        messagebox.showerror("Ошибка", f"Длина должна быть от {MIN_LENGTH} до {MAX_LENGTH}")
        return
    
    use_digits = var_digits.get()
    use_letters = var_letters.get()
    use_special = var_special.get()
    
    password = generate_password(length, use_digits, use_letters, use_special)
    if not password:
        messagebox.showerror("Ошибка", "Выберите хотя бы один тип символов")
        return
    
    # Отобразить пароль
    entry_password.delete(0, tk.END)
    entry_password.insert(0, password)
    
    # Добавить в историю
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    new_entry = {'password': password, 'time': timestamp}
    history.append(new_entry)
    save_history(history)
    update_history_table()

# Обновление таблицы истории
def update_history_table():
    for row in tree.get_children():
        tree.delete(row)
    for item in reversed(history):
        tree.insert('', 'end', values=(item['password'], item['time']))

# Инициализация
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("600x400")

# Переменные
password_length = tk.IntVar(value=12)
var_digits = tk.BooleanVar()
var_letters = tk.BooleanVar()
var_special = tk.BooleanVar()

# История
history = load_history()

# Элементы интерфейса

# Ползунок длины пароля
label_length = tk.Label(root, text="Длина пароля:")
label_length.pack(pady=5)

scale_length = tk.Scale(root, from_=6, to=32, orient=tk.HORIZONTAL, variable=password_length)
scale_length.pack(pady=5)

# Чекбоксы
frame_checks = tk.Frame(root)
frame_checks.pack(pady=5)

check_digits = tk.Checkbutton(frame_checks, text="Цифры (0-9)", variable=var_digits)
check_digits.grid(row=0, column=0, padx=5)

check_letters = tk.Checkbutton(frame_checks, text="Буквы (A-Z, a-z)", variable=var_letters)
check_letters.grid(row=0, column=1, padx=5)

check_special = tk.Checkbutton(frame_checks, text="Спецсимволы", variable=var_special)
check_special.grid(row=0, column=2, padx=5)

# Кнопка генерации
btn_generate = tk.Button(root, text="Генерировать", command=on_generate)
btn_generate.pack(pady=10)

# Поле для отображения пароля
entry_password = tk.Entry(root, font=('Arial', 14), width=40)
entry_password.pack(pady=5)

# Таблица истории
label_history = tk.Label(root, text="История паролей:")
label_history.pack(pady=5)

columns = ('Password', 'Time')
tree = ttk.Treeview(root, columns=columns, show='headings')
tree.heading('Password', text='Пароль')
tree.heading('Time', text='Время')
tree.pack(expand=True, fill='both', padx=10, pady=5)

# Обновление таблицы при запуске
update_history_table()

# Запуск основного цикла
root.mainloop()