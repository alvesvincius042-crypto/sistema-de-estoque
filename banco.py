"""Acesso ao banco de dados MySQL."""

import configparser
from contextlib import contextmanager
from pathlib import Path

import mysql.connector

ARQUIVO_CONFIG = Path(__file__).with_name("config.ini")


def ler_config():
    # interpolation=None permite usar o caractere % na senha.
    config = configparser.ConfigParser(interpolation=None)
    if not config.read(ARQUIVO_CONFIG, encoding="utf-8"):
        raise FileNotFoundError(
            "Arquivo config.ini não encontrado. "
            "Copie config.exemplo.ini com o nome config.ini."
        )
    return dict(config["mysql"])


@contextmanager
def abrir_cursor():
    """Abre a conexão, salva as alterações e sempre fecha no final."""
    conexao = mysql.connector.connect(**ler_config())
    try:
        cursor = conexao.cursor()
        yield cursor
        conexao.commit()
    finally:
        conexao.close()


def cadastrar(nome, quantidade, preco):
    with abrir_cursor() as cursor:
        cursor.execute(
            "INSERT INTO produtos (nome, quantidade, preco) VALUES (%s, %s, %s)",
            (nome, quantidade, preco),
        )


def listar(busca=""):
    """Lista os produtos cujo nome contém o texto da busca."""
    with abrir_cursor() as cursor:
        cursor.execute(
            "SELECT id, nome, quantidade, preco FROM produtos "
            "WHERE LOCATE(%s, nome) > 0 ORDER BY nome, id",
            (busca,),
        )
        return cursor.fetchall()


def atualizar(id_produto, nome, quantidade, preco):
    with abrir_cursor() as cursor:
        cursor.execute(
            "UPDATE produtos SET nome = %s, quantidade = %s, preco = %s "
            "WHERE id = %s",
            (nome, quantidade, preco, id_produto),
        )


def excluir(id_produto):
    with abrir_cursor() as cursor:
        cursor.execute("DELETE FROM produtos WHERE id = %s", (id_produto,))
