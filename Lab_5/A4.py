from collections import Counter
from itertools import zip_longest
from pathlib import Path
Расшифровка RLE-кодирования
def decode_rle(sequence):
sequence = "".join(sequence.split()).upper()
result = []
i = 0

while i < len(sequence):
    if sequence[i].isdigit():
        j = i

        while j < len(sequence) and sequence[j].isdigit():
            j += 1

        if j == len(sequence) or not sequence[j].isalpha():
            raise ValueError("Ошибка RLE-кодирования")

        count = int(sequence[i:j])

        if count < 1:
            raise ValueError("Некорректное количество повторений")

        result.append(sequence[j] * count)
        i = j + 1

    else:
        if not sequence[i].isalpha():
            raise ValueError("Недопустимый символ")

        result.append(sequence[i])
        i += 1

return "".join(result)
Чтение файла с последовательностями
def load_sequences(filename):
proteins = {}
with open(filename, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        if not line.strip():
            continue

        parts = line.rstrip("\n").split("\t")

        if len(parts) != 3:
            raise ValueError(
                f"Ошибка формата в строке {line_number}"
            )

        name, organism, sequence = parts

        proteins[name.strip()] = {
            "organism": organism.strip(),
            "sequence": decode_rle(sequence)
        }

return proteins
Операция SEARCH
def search(proteins, sequence):
sequence = decode_rle(sequence)
matches = []
for name, data in proteins.items():
    if sequence in data["sequence"]:
        matches.append((name, data["organism"]))

return matches
Операция DIFF
def diff(proteins, protein1, protein2):
if protein1 not in proteins or protein2 not in proteins:
return None
sequence1 = proteins[protein1]["sequence"]
sequence2 = proteins[protein2]["sequence"]

difference = sum(
    a != b for a, b in zip_longest(
        sequence1, sequence2, fillvalue=None
    )
)

return difference
Операция MODE
def mode(proteins, protein_name):
if protein_name not in proteins:
return None, None
sequence = proteins[protein_name]["sequence"]

counts = Counter(sequence)

if not counts:
    return None, 0

max_count = max(counts.values())

# При равенстве выбираем букву по алфавиту
amino_acid = sorted(
    letter for letter, count in counts.items()
    if count == max_count
)[0]

return amino_acid, max_count
Выполнение команд из файла
def run_commands(proteins, commands_file, output_file, student_name):
with open(commands_file, "r", encoding="utf-8") as file:
    commands = [
        line.rstrip("\n")
        for line in file
        if line.strip()
    ]

output = [
    student_name,
    "Genetic Searching",
    ""
]

for number, command in enumerate(commands, start=1):

    parts = command.split("\t")
    operation = parts[0].lower()

    number_text = f"{number:03d}"

    # Поиск последовательности
    if operation == "search" and len(parts) == 2:

        sequence = parts[1].strip()

        output.append(
            f"{number_text} search {sequence}"
        )

        matches = search(proteins, sequence)

        if matches:
            output.append("organism                         protein")

            for name, organism in matches:
                output.append(f"{organism:30} {name}")
        else:
            output.append("organism")
            output.append("NOT FOUND")

    # Сравнение двух белков
    elif operation == "diff" and len(parts) == 3:

        protein1 = parts[1].strip()
        protein2 = parts[2].strip()

        output.append(
            f"{number_text} diff {protein1} {protein2}"
        )

        result = diff(proteins, protein1, protein2)

        output.append("amino-acids difference:")

        if result is None:
            output.append(
                f"MISSING: {protein1} или {protein2}"
            )
        else:
            output.append(str(result))

    # Поиск наиболее частой аминокислоты
    elif operation == "mode" and len(parts) == 2:

        protein_name = parts[1].strip()

        output.append(
            f"{number_text} mode {protein_name}"
        )

        amino_acid, count = mode(proteins, protein_name)

        output.append("amino-acid occurs:")

        if amino_acid is None:
            output.append(f"MISSING: {protein_name}")
        else:
            output.append(amino_acid)
            output.append(str(count))

    else:
        output.append(
            f"{number_text} ERROR: некорректная команда"
        )

    output.append("-" * 70)

# Запись результатов в выходной файл
with open(output_file, "w", encoding="utf-8") as file:
    file.write("\n".join(output))
def main():
folder = Path(__file__).resolve().parent

sequences_file = folder / "sequences.txt"
commands_file = folder / "commands.txt"
output_file = folder / "genedata.txt"

try:
    proteins = load_sequences(sequences_file)

    student_name = input("Введите имя и фамилию: ")

    run_commands(
        proteins,
        commands_file,
        output_file,
        student_name
    )

    print("Результат сохранён в genedata.txt")

except FileNotFoundError as error:
    print("Файл не найден:", error.filename)

except (ValueError, OSError) as error:
    print("Ошибка:", error)
if name == "main":
main()
