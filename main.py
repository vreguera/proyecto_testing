def es_palindromo(texto: str) -> bool:
    """Devuelve True si el texto es un palíndromo (ignorando espacios y mayúsculas)."""
    limpio = texto.replace(" ", "").lower()
    return limpio == limpio[::-1]


def es_primo(numero: int) -> bool:
    """Devuelve True si el número entero dado es primo."""
    if numero < 2:
        return False
    if numero == 2:
        return True
    if numero % 2 == 0:
        return False
    for i in range(3, int(numero ** 0.5) + 1, 2):
        if numero % i == 0:
            return False
    return True


def celsius_a_fahrenheit(celsius: float) -> float:
    """Convierte una temperatura de Celsius a Fahrenheit."""
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    print(es_palindromo("Anita lava la tina"))
    print(es_primo(17))
    print(celsius_a_fahrenheit(100))
