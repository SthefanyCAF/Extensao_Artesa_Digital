"""Conferência cruzada planilha x banco (indicador "integridade da migração": 100% dos registros conferidos).

Lê os CSV de novo, por outro caminho (módulo csv, sem pandas), e compara CADA linha com o banco.
Termina com código 1 se houver qualquer divergência.

Uso (na pasta do capítulo):   python Src/conferir_migracao.py
"""
import csv
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIGEM = RAIZ / "Dados_Ficticios" / "Planilhas_Origem"
BANCO = RAIZ / "Banco" / "artesa.db"


def linhas(nome, origem):
    with open(origem / nome, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def n(txt):
    return float(txt.replace(",", ".")) if txt != "" else None


def iso(txt):
    return datetime.strptime(txt, "%d/%m/%Y").strftime("%Y-%m-%d")


def vazio(x):
    return x if x != "" else None


def conferir(banco=BANCO, origem=ORIGEM):
    """Devolve (conferidos, divergencias[list de textos])."""
    con = sqlite3.connect(str(banco))
    ok, div = 0, []

    def comparar(tabela, ident, esperado, obtido):
        nonlocal ok
        if esperado == obtido:
            ok += 1
        else:
            div.append("%s %s: planilha=%r banco=%r" % (tabela, ident, esperado, obtido))

    pars = linhas("parametros.csv", origem)
    for pa in pars:
        r = con.execute("SELECT valor FROM Parametros WHERE chave=?", (pa["chave"],)).fetchone()
        comparar("Parametros", pa["chave"], n(pa["valor"]), r[0] if r else None)
    comparar("Parametros", "contagem", len(pars), con.execute("SELECT COUNT(*) FROM Parametros").fetchone()[0])

    prods = linhas("produtos.csv", origem)
    for i, p in enumerate(prods, 1):
        r = con.execute("SELECT codigo, nome, categoria, custo_producao, preco_venda, tempo_producao_min FROM Produtos WHERE id_produto=?", (i,)).fetchone()
        comparar("Produtos", p["codigo"], (p["codigo"], p["produto"], p["categoria"], n(p["custo_producao"]), n(p["preco_venda"]), int(p["tempo_producao_min"])), r)
    ids = {p["codigo"]: i for i, p in enumerate(prods, 1)}
    comparar("Produtos", "contagem", len(prods), con.execute("SELECT COUNT(*) FROM Produtos").fetchone()[0])

    mats = linhas("materiais.csv", origem)
    for i, m in enumerate(mats, 1):
        r = con.execute("SELECT codigo, nome, unidade, custo_unitario, qtd_estoque, estoque_minimo FROM Materiais WHERE id_material=?", (i,)).fetchone()
        comparar("Materiais", m["codigo"], (m["codigo"], m["material"], m["unidade"], n(m["custo_unitario"]), n(m["qtd_estoque"]), n(m["estoque_minimo"])), r)
    comparar("Materiais", "contagem", len(mats), con.execute("SELECT COUNT(*) FROM Materiais").fetchone()[0])

    vend = linhas("vendas.csv", origem)
    for i, v in enumerate(vend, 1):
        r = con.execute("SELECT pedido, id_produto, data_venda, quantidade, canal_venda, valor_total, forma_pagamento, tipo_cliente, nota_fiscal "
                        "FROM Vendas WHERE id_venda=?", (i,)).fetchone()
        esp = (int(v["pedido"]), ids[v["codigo_produto"]], iso(v["data"]), int(v["qtd"]), v["origem"],
               round(int(v["qtd"]) * n(v["preco_unitario"]), 2), v["forma_pagamento"], vazio(v["tipo_cliente"]), vazio(v["nota_fiscal"]))
        comparar("Vendas", "linha %d" % i, esp, r)
    comparar("Vendas", "contagem", len(vend), con.execute("SELECT COUNT(*) FROM Vendas").fetchone()[0])
    soma_planilha = round(sum(int(v["qtd"]) * n(v["preco_unitario"]) for v in vend), 2)
    soma_banco = round(con.execute("SELECT SUM(valor_total) FROM Vendas").fetchone()[0], 2)
    comparar("Vendas", "soma do valor_total", soma_planilha, soma_banco)

    fb = linhas("feedback.csv", origem)
    for i, f in enumerate(fb, 1):
        r = con.execute("SELECT data, momento, pergunta, resposta, valor_numerico FROM Feedback WHERE id_registro=?", (i,)).fetchone()
        comparar("Feedback", "linha %d" % i, (iso(f["data"]), f["momento"], f["pergunta"], vazio(f["resposta"]), n(f["valor_numerico"])), r)
    comparar("Feedback", "contagem", len(fb), con.execute("SELECT COUNT(*) FROM Feedback").fetchone()[0])
    con.close()
    return ok, div


def main():
    ok, div = conferir()
    print("Registros conferidos corretamente: %d | divergências: %d" % (ok, len(div)))
    for d in div[:20]:
        print("  DIVERGÊNCIA:", d)
    sys.exit(1 if div else 0)


if __name__ == "__main__":
    main()
