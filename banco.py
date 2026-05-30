import sqlite3
import pandas as pd
from pathlib import Path


PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_DADOS = PASTA_PROJETO / "dados"
PASTA_DADOS.mkdir(exist_ok=True)

CAMINHO_BANCO = PASTA_DADOS / "ceps.db"


def conectar():
    return sqlite3.connect(CAMINHO_BANCO)


def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS consultas_cep (
            cep TEXT PRIMARY KEY,
            estado TEXT,
            cidade TEXT,
            bairro TEXT,
            rua TEXT,
            servico TEXT,
            consultado_em TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conexao.commit()
    conexao.close()


def salvar_cep(dados):
    conexao = conectar()

    conexao.execute("""
        INSERT OR REPLACE INTO consultas_cep (
            cep, estado, cidade, bairro, rua, servico
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        dados.get("cep"),
        dados.get("state"),
        dados.get("city"),
        dados.get("neighborhood"),
        dados.get("street"),
        dados.get("service")
    ))

    conexao.commit()
    conexao.close()


def carregar_ceps():
    criar_tabela()

    conexao = conectar()

    df = pd.read_sql_query("""
        SELECT cep, estado, cidade, bairro, rua, servico, consultado_em
        FROM consultas_cep
        ORDER BY consultado_em DESC
    """, conexao)

    conexao.close()

    return df


if __name__ == "__main__":
    criar_tabela()
    print("Banco criado/verificado com sucesso.")
    print("Banco usado:", CAMINHO_BANCO)