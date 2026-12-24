"""Cria o banco SQLite do Ateliê (FICTÍCIO): tabelas, índices e views, a partir de Banco/sql/.

Uso (na pasta do capítulo):   python Src/criar_banco.py            (cria/recria Banco/artesa.db, vazio)
Só usa a biblioteca padrão do Python (3.9+; o SQLite precisa ser 3.25 ou mais novo por causa do RANK).
"""
import sqlite3
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SQL = RAIZ / "Banco" / "sql"
BANCO = RAIZ / "Banco" / "artesa.db"


def conectar(caminho=BANCO):
    con = sqlite3.connect(str(caminho))
    con.execute("PRAGMA foreign_keys = ON")
    return con


def criar(caminho=BANCO, recriar=True):
    """Cria o banco vazio (tabelas + views). Com recriar=True apaga o arquivo anterior."""
    caminho = Path(caminho)
    if caminho != Path(":memory:") and str(caminho) != ":memory:":
        caminho.parent.mkdir(parents=True, exist_ok=True)
        if recriar and caminho.exists():
            caminho.unlink()
    con = conectar(caminho)
    con.executescript((SQL / "schema.sql").read_text(encoding="utf-8"))
    con.executescript((SQL / "views.sql").read_text(encoding="utf-8"))
    con.commit()
    return con


def main():
    if sqlite3.sqlite_version_info < (3, 25):
        sys.exit("SQLite %s é antigo demais (precisa de 3.25+)." % sqlite3.sqlite_version)
    con = criar()
    tabelas = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    views = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='view' ORDER BY name")]
    print("Banco criado em", BANCO)
    print("Tabelas (%d): %s" % (len(tabelas), ", ".join(tabelas)))
    print("Views (%d): %s" % (len(views), ", ".join(views)))
    con.close()


if __name__ == "__main__":
    main()
