BRACKETS_INFO = {
    ")": "(",
    "]": "[",
    "}": "{"
}

def check_brackets(s: str) -> bool:
    stack = []
    for char in s:
        if char in BRACKETS_INFO.values():  
            stack.append(char)
        elif char in BRACKETS_INFO.keys():  
            if not stack or stack[-1] != BRACKETS_INFO[char]:
                print("Строка не существует: ошибка скобок")
                return False
            stack.pop()
        else:
            continue
    if not stack:
        return True
    else:
        print("Строка не существует: ошибка скобок")
        return False

def evaluate_expression(expr: str):
    if not check_brackets(expr):
        return

    if not expr.endswith("="):
        print("Выражение должно оканчиваться '='")
        return

    expr = expr[:-1]

    if "/0" in expr.replace(" ", ""):
        print("Ошибка: деление на 0")
        return

    try:
        result = eval(expr)
        print("Результат:", result)
    except ZeroDivisionError:
        print("Ошибка: деление на 0")
    except Exception as e:
        print("Ошибка в выражении:", e)

while True:
    user_input = input("Введите арифметическое выражение (оканчивается '='): ")
    evaluate_expression(user_input)
    print()
