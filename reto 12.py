# Reto #12: Eliminando caracteres
# out1: caracteres de str1 que NO están en str2
# out2: caracteres de str2 que NO están en str1

def eliminar_caracteres(str1: str, str2: str) -> None:
    out1 = "".join(c for c in str1 if c not in str2)
    out2 = "".join(c for c in str2 if c not in str1)

    print(f"out1: {out1}")
    print(f"out2: {out2}")


if __name__ == "__main__":
    eliminar_caracteres("hola mundo", "adios mundo")