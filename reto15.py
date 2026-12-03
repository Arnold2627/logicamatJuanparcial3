# Reto #15: ¿Es un número de Armstrong?
# Un número es de Armstrong (narcisista) si es igual a la suma de sus dígitos
# elevados a la cantidad de dígitos. Ejemplo: 153 = 1^3 + 5^3 + 3^3

def es_armstrong(numero: int) -> bool:
    if numero < 0:
        return False

    digitos = str(numero)
    cantidad = len(digitos)
    suma = sum(int(d) ** cantidad for d in digitos)

    return suma == numero


if __name__ == "__main__":
    print(es_armstrong(153))   # True
    print(es_armstrong(9474))  # True  (9^4+4^4+7^4+4^4)
    print(es_armstrong(123))   # False
    print([n for n in range(1, 1000) if es_armstrong(n)])