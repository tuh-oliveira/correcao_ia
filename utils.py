import re

def clean_text(texto):

    texto = texto.replace("\n", " ")

    # remover caracteres estranhos
    texto = re.sub(r"[^a-zA-ZÀ-ÿ0-9.,!?;:()\- ]", "", texto)

    # remover espaços duplicados
    texto = re.sub(r"\s+", " ", texto)

    return texto.strip()