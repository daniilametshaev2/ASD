BRACKETS_INFO = {
    ")": "(",
    "]": "[",
    "}": "{"
}

def check_brackets(s: str) -> bool:
    stack = []
    for char in s:
        if char in BRACKETS_INFO.values():  # открывающая скобка
            stack.append(char)
        elif char in BRACKETS_INFO.keys():  # закрывающая скобка
            if not stack or stack[-1] != BRACKETS_INFO[char]:
                print("Строка не существует")
                return False
            stack.pop()
        else:
            print("Введён неправильный символ!")
            return False

    if not stack:
        print("Строка существует")
        return True
    else:
        print("Строка не существует")
        return False

while True:
    string = input("Введите строку: ")
    check_brackets(string)
    print()  
