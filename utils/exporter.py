def save_txt(data, filename="resultado.txt"):
    with open(filename, "w", encoding="utf-8") as file:
        for linha in data:
            file.write(linha + "\n")