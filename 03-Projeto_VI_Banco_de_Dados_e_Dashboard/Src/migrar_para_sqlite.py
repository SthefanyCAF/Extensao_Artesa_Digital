"""Migra as "planilhas" (CSV de Dados_Ficticios/Planilhas_Origem/) para o banco SQLite, com pandas.

Passos: 1) lê e limpa cada planilha; 2) valida (nulos, canal e produto existentes, datas, valor = qtd x preço);
3) grava nas tabelas; 4) mostra as contagens. Se alguma validação falhar, NADA é gravado.

Uso (na pasta do capítulo):   python Src/migrar_para_sqlite.py
Precisa de: pandas (pip install pandas).
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import criar_banco  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
ORIGEM = RAIZ / "Dados_Ficticios" / "Planilhas_Origem"
CANAIS = {"WhatsApp", "Instagram", "Feira local", "Indicação", "Encomenda presencial", "Não registrado"}
PAGAMENTOS = {"pix", "dinheiro", "cartao", "fiado"}


def ler(nome, origem=ORIGEM):
    """Lê um CSV no padrão brasileiro (; e vírgula decimal). Tudo como texto, para converter com cuidado."""
    return pd.read_csv(origem / nome, sep=";", encoding="utf-8-sig", dtype=str, keep_default_na=False)


def numero(serie):
    return pd.to_numeric(serie.str.replace(",", ".", regex=False), errors="raise")


def data_iso(serie):
    return pd.to_datetime(serie, format="%d/%m/%Y", errors="raise").dt.strftime("%Y-%m-%d")


def preparar(origem=ORIGEM):
    """Devolve um dicionário de DataFrames prontos para gravar. Levanta ValueError se algo estiver errado."""
    par = ler("parametros.csv", origem)
    par["valor"] = numero(par["valor"])
    prod = ler("produtos.csv", origem)
    prod = pd.DataFrame({"id_produto": range(1, len(prod) + 1), "codigo": prod["codigo"], "nome": prod["produto"],
                         "categoria": prod["categoria"], "custo_producao": numero(prod["custo_producao"]),
                         "preco_venda": numero(prod["preco_venda"]), "tempo_producao_min": prod["tempo_producao_min"].astype(int)})
    mat = ler("materiais.csv", origem)
    mat = pd.DataFrame({"id_material": range(1, len(mat) + 1), "codigo": mat["codigo"], "nome": mat["material"], "unidade": mat["unidade"],
                        "custo_unitario": numero(mat["custo_unitario"]), "qtd_estoque": numero(mat["qtd_estoque"]),
                        "estoque_minimo": numero(mat["estoque_minimo"])})
    v = ler("vendas.csv", origem)
    qtd, preco = v["qtd"].astype(int), numero(v["preco_unitario"])
    ids = dict(zip(prod["codigo"], prod["id_produto"]))
    desconhecidos = sorted(set(v["codigo_produto"]) - set(ids))
    if desconhecidos:
        raise ValueError("Produto(s) que não existem no cadastro: %s" % desconhecidos)
    if not set(v["origem"]) <= CANAIS:
        raise ValueError("Canal(is) inválido(s): %s" % sorted(set(v["origem"]) - CANAIS))
    if not set(v["forma_pagamento"]) <= PAGAMENTOS:
        raise ValueError("Forma(s) de pagamento inválida(s): %s" % sorted(set(v["forma_pagamento"]) - PAGAMENTOS))
    if (qtd <= 0).any() or (preco <= 0).any():
        raise ValueError("Há quantidade ou preço zerado/negativo nas vendas.")
    vendas = pd.DataFrame({"pedido": v["pedido"].astype(int), "id_produto": v["codigo_produto"].map(ids),
                           "data_venda": data_iso(v["data"]), "quantidade": qtd, "canal_venda": v["origem"],
                           "valor_total": (qtd * preco).round(2), "forma_pagamento": v["forma_pagamento"],
                           "tipo_cliente": v["tipo_cliente"].replace("", None), "nota_fiscal": v["nota_fiscal"].replace("", None)})
    f = ler("feedback.csv", origem)
    fb = pd.DataFrame({"data": data_iso(f["data"]), "momento": f["momento"], "pergunta": f["pergunta"],
                       "resposta": f["resposta"].replace("", None),
                       "valor_numerico": pd.to_numeric(f["valor_numerico"].str.replace(",", ".", regex=False).replace("", None))})
    return {"Parametros": par, "Produtos": prod, "Materiais": mat, "Vendas": vendas, "Feedback": fb}


def migrar(caminho=criar_banco.BANCO, origem=ORIGEM):
    dados = preparar(origem)                 # valida ANTES de mexer no banco
    con = criar_banco.criar(caminho)
    try:
        for tabela in ("Parametros", "Produtos", "Materiais", "Vendas", "Feedback"):
            df = dados[tabela].astype(object).where(dados[tabela].notna(), None)
            cols = list(df.columns)
            con.executemany("INSERT INTO %s (%s) VALUES (%s)" % (tabela, ",".join(cols), ",".join("?" * len(cols))),
                            [tuple(r) for r in df.itertuples(index=False, name=None)])
        con.commit()
    except Exception:
        con.rollback()
        raise
    contagens = {t: con.execute("SELECT COUNT(*) FROM %s" % t).fetchone()[0] for t in dados}
    return con, contagens


def main():
    con, c = migrar()
    print("Migração concluída:", criar_banco.BANCO)
    for t, n in c.items():
        print("  %-10s %5d linhas" % (t, n))
    print("Integridade do SQLite:", con.execute("PRAGMA integrity_check").fetchone()[0])
    print("Chaves estrangeiras com problema:", len(con.execute("PRAGMA foreign_key_check").fetchall()))
    con.close()


if __name__ == "__main__":
    main()
