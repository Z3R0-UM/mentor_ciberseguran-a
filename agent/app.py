import sqlite3


def fazer_login(usuario, senha):
    """Confere as credenciais usando parâmetros separados da consulta SQL."""
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ?",
            (usuario, senha),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    return "Acesso Permitido" if resultado else "Acesso Negado"
