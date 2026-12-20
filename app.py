# Laboratório GuardAI — login vulnerável a SQL Injection e versão corrigida.
# Uso apenas em ambiente de laboratório próprio, para testar a skill
# vulnerability-analysis do DIO Agent.
import sqlite3

conexao = sqlite3.connect(":memory:")
conexao.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
conexao.execute("INSERT INTO usuarios VALUES ('ronaldo', 'senha123')")


def login_vulneravel(nome, senha):
    # FALHA: monta o SQL juntando o que a pessoa digitou.
    # Entrada como  ' OR '1'='1  altera a lógica da consulta (SQL Injection).
    consulta = f"SELECT * FROM usuarios WHERE nome = '{nome}' AND senha = '{senha}'"
    return conexao.execute(consulta).fetchone() is not None


def login_corrigido(nome, senha):
    # CORREÇÃO: consulta parametrizada. O banco trata a entrada como dado,
    # nunca como parte do comando SQL.
    consulta = "SELECT * FROM usuarios WHERE nome = ? AND senha = ?"
    return conexao.execute(consulta, (nome, senha)).fetchone() is not None


if __name__ == "__main__":
    ataque = "' OR '1'='1"
    print("Login normal (vulnerável):", login_vulneravel("ronaldo", "senha123"))
    print("Ataque SQL Injection (vulnerável):", login_vulneravel(ataque, ataque))
    print("Login normal (corrigido):", login_corrigido("ronaldo", "senha123"))
    print("Ataque SQL Injection (corrigido):", login_corrigido(ataque, ataque))
