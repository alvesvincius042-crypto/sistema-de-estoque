"""Valida e converte o que a pessoa digita no formulário."""

import re
from decimal import Decimal

QUANTIDADE_MAXIMA = 2_147_483_647  # limite do tipo INT no MySQL
PRECO_MAXIMO = Decimal("99999999.99")  # limite do DECIMAL(10, 2)


def validar_nome(texto):
    nome = texto.strip()
    if not nome:
        raise ValueError("Informe o nome do produto.")
    if len(nome) > 100:
        raise ValueError("O nome deve ter no máximo 100 caracteres.")
    return nome


def validar_quantidade(texto):
    texto = texto.strip()
    if not re.fullmatch(r"[0-9]+", texto):
        raise ValueError("A quantidade deve ser um número inteiro, sem sinal.")
    quantidade = int(texto)
    if quantidade > QUANTIDADE_MAXIMA:
        raise ValueError("A quantidade é grande demais.")
    return quantidade


def validar_preco(texto):
    """Aceita formatos como 1500, 1500,50, 1500.50 e 1.500,50."""
    texto = texto.replace("R$", "").strip()

    tem_milhar = re.fullmatch(r"[0-9]{1,3}(\.[0-9]{3})+(,[0-9]{1,2})?", texto)
    if tem_milhar:
        texto = texto.replace(".", "")
    texto = texto.replace(",", ".")

    if not re.fullmatch(r"[0-9]+(\.[0-9]{1,2})?", texto):
        raise ValueError("Preço inválido. Exemplo: 1500,50")

    # Decimal evita os erros de arredondamento do float com dinheiro.
    preco = Decimal(texto)
    if preco > PRECO_MAXIMO:
        raise ValueError("O preço é grande demais.")
    return preco


def formatar_preco(preco):
    """Converte 1500.5 em 'R$ 1.500,50'."""
    texto = f"{preco:,.2f}"
    return "R$ " + texto.replace(",", "_").replace(".", ",").replace("_", ".")
