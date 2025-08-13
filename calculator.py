import tkinter as tk
from tkinter import ttk
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        # Переменные для хранения данных
        self.current_number = ""
        self.first_number = 0
        self.operation = ""
        self.new_number = True
        
        # Создание интерфейса
        self.create_widgets()
        
        # Стили
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
    def create_widgets(self):
        # Дисплей
        self.display_frame = tk.Frame(self.root, bg="#2c3e50")
        self.display_frame.pack(fill="x", padx=10, pady=10)
        
        self.display = tk.Label(
            self.display_frame,
            text="0",
            font=("Arial", 32, "bold"),
            bg="#2c3e50",
            fg="white",
            anchor="e",
            padx=20,
            pady=20
        )
        self.display.pack(fill="x")
        
        # Кнопки
        self.buttons_frame = tk.Frame(self.root, bg="#34495e")
        self.buttons_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Конфигурация кнопок
        button_config = [
            ('C', 0, 0, 1, 1, "#e74c3c"),
            ('±', 0, 1, 1, 1, "#95a5a6"),
            ('%', 0, 2, 1, 1, "#95a5a6"),
            ('÷', 0, 3, 1, 1, "#f39c12"),
            ('7', 1, 0, 1, 1, "#34495e"),
            ('8', 1, 1, 1, 1, "#34495e"),
            ('9', 1, 2, 1, 1, "#34495e"),
            ('×', 1, 3, 1, 1, "#f39c12"),
            ('4', 2, 0, 1, 1, "#34495e"),
            ('5', 2, 1, 1, 1, "#34495e"),
            ('6', 2, 2, 1, 1, "#34495e"),
            ('-', 2, 3, 1, 1, "#f39c12"),
            ('1', 3, 0, 1, 1, "#34495e"),
            ('2', 3, 1, 1, 1, "#34495e"),
            ('3', 3, 2, 1, 1, "#34495e"),
            ('+', 3, 3, 1, 1, "#f39c12"),
            ('0', 4, 0, 2, 1, "#34495e"),
            ('.', 4, 2, 1, 1, "#34495e"),
            ('=', 4, 3, 1, 1, "#27ae60"),
        ]
        
        # Создание кнопок
        for (text, row, col, rowspan, colspan, color) in button_config:
            button = tk.Button(
                self.buttons_frame,
                text=text,
                font=("Arial", 18, "bold"),
                bg=color,
                fg="white",
                relief="flat",
                command=lambda t=text: self.button_click(t)
            )
            button.grid(row=row, column=col, rowspan=rowspan, columnspan=colspan, 
                       padx=2, pady=2, sticky="nsew")
            
        # Настройка сетки
        for i in range(5):
            self.buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.buttons_frame.grid_columnconfigure(i, weight=1)
            
    def button_click(self, value):
        if value.isdigit() or value == '.':
            self.handle_number(value)
        elif value in ['+', '-', '×', '÷']:
            self.handle_operator(value)
        elif value == '=':
            self.calculate()
        elif value == 'C':
            self.clear()
        elif value == '±':
            self.negate()
        elif value == '%':
            self.percentage()
            
    def handle_number(self, value):
        if self.new_number:
            self.current_number = value
            self.new_number = False
        else:
            if value == '.' and '.' in self.current_number:
                return
            self.current_number += value
        self.update_display()
        
    def handle_operator(self, value):
        if self.current_number:
            if self.operation and not self.new_number:
                self.calculate()
            self.first_number = float(self.current_number)
            self.operation = value
            self.new_number = True
            
    def calculate(self):
        if not self.current_number or not self.operation:
            return
            
        second_number = float(self.current_number)
        result = 0
        
        if self.operation == '+':
            result = self.first_number + second_number
        elif self.operation == '-':
            result = self.first_number - second_number
        elif self.operation == '×':
            result = self.first_number * second_number
        elif self.operation == '÷':
            if second_number == 0:
                self.display.config(text="Ошибка")
                return
            result = self.first_number / second_number
            
        self.current_number = str(result)
        self.operation = ""
        self.new_number = True
        self.update_display()
        
    def clear(self):
        self.current_number = ""
        self.first_number = 0
        self.operation = ""
        self.new_number = True
        self.display.config(text="0")
        
    def negate(self):
        if self.current_number and self.current_number != "0":
            if self.current_number.startswith('-'):
                self.current_number = self.current_number[1:]
            else:
                self.current_number = '-' + self.current_number
            self.update_display()
            
    def percentage(self):
        if self.current_number:
            try:
                result = float(self.current_number) / 100
                self.current_number = str(result)
                self.update_display()
            except ValueError:
                pass
                
    def update_display(self):
        if not self.current_number:
            self.display.config(text="0")
        else:
            # Ограничиваем количество знаков после запятой
            try:
                num = float(self.current_number)
                if num.is_integer():
                    self.display.config(text=str(int(num)))
                else:
                    self.display.config(text=f"{num:.8f}".rstrip('0').rstrip('.'))
            except ValueError:
                self.display.config(text=self.current_number)

def main():
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()