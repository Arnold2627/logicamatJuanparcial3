# Reto #13: ¿Es un palíndromo?
# Se ignoran espacios, signos de puntuación, tildes y mayúsculas.

import unicodedata


def es_palindromo(texto: str) -> bool:
    # Quitar tildes: descomponer los caracteres y descartar las marcas
    normalizado = unicodedata.normalize("NFD", texto)
    sin_tildes = "".join(c for c in normalizado if unicodedata.category(c) != "Mn")

    # Dejar solo letras y números, en minúsculas
    limpio = "".join(c.lower() for c in sin_tildes if c.isalnum())

    return limpio == limpio[::-1]


if __name__ == "__main__":
    print(es_palindromo("Ana lleva al oso la avellana."))  # True
    print(es_palindromo("Anita lava la tina"))             # True
    print(es_palindromo("Hola mundo"))                     # False