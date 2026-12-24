"""Exporta as tabelas e as views do banco para CSV (pasta Exports_PowerBI/), o caminho mais simples para o Power BI.

O Power BI Desktop não tem conector nativo de SQLite. Há dois caminhos: (1) instalar o driver ODBC do SQLite e ligar direto no
arquivo .db; (2) exportar para CSV e importar. Este script faz o caminho (2). Formato: ponto e vírgula, vírgula decimal, UTF-8 com BOM.

Uso (na pasta do capítulo):   python Src/exportar_views_csv.py
"""
import csv
import sqlite3
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import criar_banco  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "Exports_PowerBI"
TABELAS = {   # arquivo -> consulta
    "Produtos": "SELECT id_produto, codigo, nome, categoria, custo_producao, preco_venda, tempo_producao_min FROM Produtos ORDER BY id_produto",
    "Vendas": "SELECT * FROM vw_vendas_detalhe ORDER BY id_venda",
    "Materiais": "SELECT * FROM vw_estoque_situacao ORDER BY codigo_material",
    "Feedback": "SELECT pergunta, antes, depois FROM vw_feedback_antes_depois ORDER BY pergunta",
    "Margem_Produto": "SELECT * FROM vw_margem_produto ORDER BY margem_atual DESC",
    "Limite_MEI": "SELECT * FROM vw_limite_mei ORDER BY ano",
    "Notas_Pendentes": "SELECT * FROM vw_notas_pendentes ORDER BY pedido",
}


def fmt(x):
    if isinstance(x, float):
        return ("%.6f" % x).rstrip("0").rstrip(".").replace(".", ",")
    return "" if x is None else x


def exportar(con, saida=SAIDA):
    saida = Path(saida)
    saida.mkdir(parents=True, exist_ok=True)
    contagens = {}
    for nome, sql in TABELAS.items():
        cur = con.execute(sql)
        cab = [d[0] for d in cur.description]
        linhas = cur.fetchall()
        with open(saida / (nome + ".csv"), "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, delimiter=";", lineterminator="\n")
            w.writerow(cab)
            w.writerows([[fmt(x) for x in r] for r in linhas])
        contagens[nome] = len(linhas)
    # tabela de datas (o Power BI usa para filtrar por mês e ano)
    ini, fim = con.execute("SELECT MIN(data_venda), MAX(data_venda) FROM Vendas").fetchone()
    d, fim = date.fromisoformat(ini[:8] + "01"), date.fromisoformat(fim)
    with open(saida / "Calendario.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";", lineterminator="\n")
        w.writerow(["data", "ano", "mes", "ano_mes"])
        n = 0
        while d <= fim:
            w.writerow([d.isoformat(), d.year, d.month, d.strftime("%Y-%m")])
            d += timedelta(days=1)
            n += 1
    contagens["Calendario"] = n
    return contagens


def main():
    con = criar_banco.conectar()
    c = exportar(con)
    for k, v in c.items():
        print("  %-16s %5d linhas" % (k + ".csv", v))
    con.close()


if __name__ == "__main__":
    main()
