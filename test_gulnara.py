# Задача 1 Статистика списка

list1 = [1, 34, 56, 5, 7, 18]

list_min = min(list1)
list_max = max(list1)
list_sum = sum(list1)
list_len = len(list1)
list_avg = sum(list1) / len(list1)
print(list_min, list_max, list_sum, list_avg)


# Задача 2 — Подсчёт слов
words= ("Привет мир привет Python мир мир")
count_words = words.count(" ")
print(count_words)

count_words1 = words.lower()
print(count_words1)



# Задача 3 — Калькулятор
num1 = int(input("Введите 1 число: "))
command = input("Выберите оперцию: +, -, *, / :")
num2 = int(input("Введите 2 число: "))
if command == "+":
    result = num1 + num2
elif command == "-":
    result = num1 - num2
elif command == "*":
    result = num1 * num2
elif command == "/":
    result = num1 / num2
print("Ответ", result)


# Задача 4
season = int(input("Введите число месяца: "))
if season < 4:
    print("Зима")
elif season < 7 and season >3: 
    print("Весна")
elif season < 10 and season > 6:
    print("Лето")
elif season < 13 and season > 9:
    print("Осень")
else:
    print("Неверный месяц")


# Задача 5 — Безопасный ввод

def safe_input(prompt, type_func):
    attempts = 0
    max_attempts = 3

    while attempts < max_attempts:
        user_input = input(prompt)
        try:
            result = type_func(user_input)
            return result
        except ValueError:
            attempts += 1
            remaining = max_attempts - attempts
            print(f"Ошибка! Попробуйте ещё раз. {type_func.__name__}.")
            if remaining > 0:
                print(f"Осталось попыток: {remaining}")
            else:
                print("Попыток не осталрсь.")

    return None

age = safe_input("Введите ваш возраст: ", int)
print(f"Результат: {age}\n")

# Задача 11 — Таймер

# Задача 16 — Магические методы: Money 
class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __add__(self, other):
        if self.currency != other.currency:
            return "Невозможно сложить разные валюты"
        return Money(self.amount + other.amount, self.currency)

    def __eq__(self, other):
        return self.amount == other.amount and self.currency == other.currency

    def __lt__(self, other):
        if self.currency != other.currency:
            return "Нельзя сравнить разные валюты"
        return self.amount < other.amount
    
    def __str__(self):
        return f"{self.amount} {self.currency}"
    
m1 = Money(100, "USD")
m2 = Money(50, "USD")
m3 = Money(70, "EUR")

print(m1 + m2)
print(m1 == m2)
print(m2 < m1)
print(m1 + m3) 

