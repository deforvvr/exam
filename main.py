import tkinter as tk
from tkinter import messagebox


def calculate():
    try:
        # Получаем значения из полей ввода
        num1 = float(entry1.get())
        num2 = float(entry2.get())

        # Выполняем выбранную операцию
        if operator.get() == "*":
            result = num1 * num2
        elif operator.get() == "/":
            if num2 == 0:
                messagebox.showerror("Ошибка", "Деление на ноль невозможно!")
                return
            result = num1 / num2
        elif operator.get() == "+":
            result = num1 + num2
        elif operator.get() == "-":
            result = num1 - num2
        elif operator.get() == "^":
            result = num1 ** num2

        # Выводим результат
        result_label.config(text=f"Результат: {result}")

    except ValueError:
        messagebox.showerror("Ошибка", "Пожалуйста, введите числа")


# Создаем главное окно
root = tk.Tk()
root.title("Калькулятор")

# Создаем поля для ввода чисел
tk.Label(root, text="Первое число:").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Второе число:").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack()

# Создаем переключатели для выбора оператора
tk.Label(root, text="Выберите операцию:").pack(pady=5)
operator = tk.StringVar(value="*")  # По умолчанию умножение

frame = tk.Frame(root)
frame.pack()

tk.Radiobutton(frame, text="Умножение (*)", variable=operator, value="*").pack(side=tk.LEFT, padx=5)
tk.Radiobutton(frame, text="Деление (/)", variable=operator, value="/").pack(side=tk.LEFT, padx=5)
tk.Radiobutton(frame, text="Сложение (+)", variable=operator, value="+").pack(side=tk.LEFT, padx=5)
tk.Radiobutton(frame, text="Вычитание (-)", variable=operator, value="-").pack(side=tk.LEFT, padx=5)
tk.Radiobutton(frame, text="Степень (^)", variable=operator, value="^").pack(side=tk.LEFT, padx=5)


# Кнопка для получения результата
tk.Button(root, text="Получить результат", command=calculate).pack(pady=10)

# Метка для вывода результата
result_label = tk.Label(root, text="Результат: ", font=("Arial", 12))
result_label.pack(pady=10)

# Запускаем приложение
root.mainloop()