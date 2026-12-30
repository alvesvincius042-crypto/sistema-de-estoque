import unittest
from decimal import Decimal

from validacao import (
    formatar_preco,
    validar_nome,
    validar_preco,
    validar_quantidade,
)


class TestValidacao(unittest.TestCase):
    def test_nome(self):
        self.assertEqual(validar_nome("  Tinta  "), "Tinta")
        for invalido in ("", "   ", "a" * 101):
            with self.subTest(invalido), self.assertRaises(ValueError):
                validar_nome(invalido)

    def test_quantidade(self):
        self.assertEqual(validar_quantidade("20"), 20)
        self.assertEqual(validar_quantidade("0"), 0)
        for invalida in ("", "-1", "2,5", "abc", "2147483648"):
            with self.subTest(invalida), self.assertRaises(ValueError):
                validar_quantidade(invalida)

    def test_preco(self):
        casos = {
            "1500": "1500",
            "1500,50": "1500.50",
            "1500.50": "1500.50",
            "1.500": "1500",
            "1.500,50": "1500.50",
            "R$ 10,00": "10.00",
        }
        for texto, esperado in casos.items():
            with self.subTest(texto):
                self.assertEqual(validar_preco(texto), Decimal(esperado))

    def test_preco_invalido(self):
        for invalido in ("", "-1", "abc", "nan", "1,999", "100000000"):
            with self.subTest(invalido), self.assertRaises(ValueError):
                validar_preco(invalido)

    def test_formatar_preco(self):
        self.assertEqual(formatar_preco(Decimal("1500.5")), "R$ 1.500,50")


if __name__ == "__main__":
    unittest.main()
