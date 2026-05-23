import pytest
from main import es_palindromo, es_primo, celsius_a_fahrenheit


class TestEsPalindromo:
    def test_palindromo_simple(self):
        assert es_palindromo("ala") is True

    def test_palindromo_con_espacios(self):
        assert es_palindromo("Anita lava la tina") is True

    def test_no_palindromo(self):
        assert es_palindromo("python") is False

    def test_palindromo_una_letra(self):
        assert es_palindromo("a") is True

    def test_palindromo_vacio(self):
        assert es_palindromo("") is True

    def test_palindromo_mayusculas(self):
        assert es_palindromo("Oso") is True


class TestEsPrimo:
    def test_numero_primo(self):
        assert es_primo(7) is True

    def test_numero_primo_grande(self):
        assert es_primo(97) is True

    def test_numero_no_primo(self):
        assert es_primo(9) is False

    def test_dos_es_primo(self):
        assert es_primo(2) is True

    def test_uno_no_es_primo(self):
        assert es_primo(1) is False

    def test_cero_no_es_primo(self):
        assert es_primo(0) is False

    def test_negativo_no_es_primo(self):
        assert es_primo(-5) is False


class TestCelsiusAFahrenheit:
    def test_punto_de_ebullicion(self):
        assert celsius_a_fahrenheit(100) == 212.0

    def test_punto_de_congelacion(self):
        assert celsius_a_fahrenheit(0) == 32.0

    def test_temperatura_negativa(self):
        assert celsius_a_fahrenheit(-40) == -40.0

    def test_temperatura_corporal(self):
        assert celsius_a_fahrenheit(37) == pytest.approx(98.6, abs=0.1)

    def test_temperatura_ambiente(self):
        assert celsius_a_fahrenheit(20) == 68.0
