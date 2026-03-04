# Створіть клас "Калькулятор" з методами для додавання, віднімання, множення та ділення.
# Виведіть результат обчислень для певного прикладу.

class Calculator:
    """Клас калькулятор з методами додавання, віднімання, множення та ділення."""

    @staticmethod
    def add(a, b): return a + b

    @staticmethod
    def subtract(a, b): return a - b

    @staticmethod
    def multiply(a, b): return a * b

    @staticmethod
    def divide(a, b):
        if b == 0: return "Невизначеність!"
        return a / b