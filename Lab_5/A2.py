import re

def split_sentences(text):
# Разделяем текст после точки, вопросительного
# и восклицательного знаков
sentences = re.split(r'(?<=[.!?])\s+', text.strip())

return [s for s in sentences if s]def main():
print("Введите текст:")
text = input()

sentences = split_sentences(text)

print("Вывод:")

for sentence in sentences:
    print(sentence)

print("Предложений в тексте:", len(sentences))if name == "main":
main()
