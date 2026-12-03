def remove_parentheses(text):
result = []
depth = 0

# Проходим по каждому символу строки
for char in text:
    if char == "(":
        depth += 1
    elif char == ")":
        if depth > 0:
            depth -= 1
    elif depth == 0:
        result.append(char)

# Удаляем лишние пробелы
return " ".join("".join(result).split())def main():
text = input("Введите исходный текст: ")

result = remove_parentheses(text)

print("Укороченный текст:", result)if name == "main":
main()
