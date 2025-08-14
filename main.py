import math
import random
from datetime import datetime

def generate_problem():
    a = random.randint(2, 10)
    b = random.randint(2, 10)
    op = random.choice(['+', '-', '*', '/', 'pow'])

    if op == '+':
        return f"{a} + {b} = ?", a + b
    elif op == '-':
        return f"{a} - {b} = ?", a - b
    elif op == '*':
        return f"{a} * {b} = ?", a * b
    elif op == '/':
        return f"{a} / {b} ≈ ?", round(a / b, 2)
    elif op == 'pow':
        return f"{a}^{b} = ?", a ** b

print(f" Время: {datetime.now().strftime('%H:%M')}")

for i in range(5):
    question, answer = generate_problem()
    print(f"Задача {i+1}: {question}")
    input("Нажми Enter чтобы получить ответ ")
    print(f"Ответ: {answer}\n")

print("Результаты вычисления: ")
print(f"2.5 * 4 = {2.5 * 4}")
print(f"100 - 37 = {100 - 37}")
print(f"2^8 = {2 ** 8}")