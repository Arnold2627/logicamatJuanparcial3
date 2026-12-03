# Reto #14: Factorial recursivo

def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos")
    if n in (0, 1):  # caso base
        return 1
    return n * factorial(n - 1)  # caso recursivo


if __name__ == "__main__":
    print(factorial(0))   # 1
    print(factorial(5))   # 120
    print(factorial(10))  # 3628800