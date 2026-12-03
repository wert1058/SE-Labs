def make_abbreviation(text):
abbreviation = []

# Разделяем текст на слова
words = text.split()

for word in words:
    # Пропускаем слова короче трёх символов
    if len(word) >= 3:
        abbreviation.append(word[0].upper())

return "".join(abbreviation)def main():
text = input("Введите слова: ")

result = make_abbreviation(text)

print("Аббревиатура:", result)if name == "main":
main()
