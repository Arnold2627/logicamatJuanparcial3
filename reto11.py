# Reto #11: Expresiones equilibradas
# Comprueba si (), {} y [] de una expresión están abiertos y cerrados en orden.

def esta_equilibrada(expresion: str) -> bool:
    pares = {")": "(", "]": "[", "}": "{"}
    pila = []

    for caracter in expresion:
        if caracter in "([{":
            pila.append(caracter)
        elif caracter in ")]}":
            # Si no hay nada que cerrar, o no coincide el tipo, no está equilibrada
            if not pila or pila.pop() != pares[caracter]:
                return False

    # Al final no debe quedar ningún delimitador abierto
    return len(pila) == 0


if __name__ == "__main__":
    print(esta_equilibrada("{ [ a * ( c + d ) ] - 5 }"))  # True
    print(esta_equilibrada("{ a * ( c + d ) ] - 5 }"))    # False
    print(esta_equilibrada("((("))                        # False
    print(esta_equilibrada(""))                           # True