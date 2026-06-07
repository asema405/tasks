import os


def process_file_content(file_path):
    """
    Открывает файл и считает строки, слова и символы.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Файл {file_path} не найден")

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.splitlines()
    num_lines = len(lines)
    num_words = len(content.split())
    num_chars = len(content)

    return {
        "lines": num_lines,
        "words": num_words,
        "characters": num_chars
    }