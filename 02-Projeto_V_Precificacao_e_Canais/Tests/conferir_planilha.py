"""Confere a SUA planilha de precificação com os números esperados (gabarito) do Projeto V.

Uso (na pasta do capítulo):
    python Tests/conferir_planilha.py 02-Precificacao/Precificacao_Artesa.xlsx

Lê os VALORES guardados pelo Excel (salve o arquivo no Excel antes de conferir) e compara com
Dados_Ficticios/Gabarito/esperado.json. Procura abas e títulos de coluna pelo NOME. Precisa do openpyxl.
Só confere o que existe: se uma aba ainda não foi construída, ela é listada como "não encontrada" (não é erro).
"""
import argparse
import json
import sys
import unicodedata
from datetime import date, datetime
from pathlib import Path

try:
    from openpyxl import load_workbook
except ImportError:
    sys.exit("Instale o openpyxl:  pip install openpyxl")

RAIZ = Path(__file__).resolve().parent.parent
TOL_R, TOL_P = 0.011, 0.0002


def norm(x):
    s = unicodedata.normalize("NFKD", str(x if x is not None else "")).encode("ascii", "ignore").decode()
    return s.strip().lower()


def tabela(ws, rotulos, max_l=30):
    """{código/rótulo da 1ª coluna: {rótulo: valor}} para a primeira linha que tem todos os rótulos."""
    alvo = {norm(r): r for r in rotulos}
    for li in range(1, max_l + 1):
        cols = {}
        for c in range(1, ws.max_column + 1):
            v = norm(ws.cell(li, c).value)
            if v in alvo:
                cols[alvo[v]] = c
        if len(cols) == len(alvo):
            out = {}
            for r in range(li + 1, ws.max_row + 1):
                chave = ws.cell(r, 1).value
                if chave in (None, ""):
                    continue
                out[str(chave)] = {k: ws.cell(r, c).value for k, c in cols.items()}
            return out
    return None


class Rel:
    def __init__(self):
        self.ok = self.bad = 0
        self.faltou = []
        self.msgs = []

    def cmp(self, onde, esperado, obtido, tol=TOL_R):
        try:
            bom = abs(float(obtido) - float(esperado)) <= tol
        except (TypeError, ValueError):
            bom = norm(obtido) == norm(esperado)
        if bom:
            self.ok += 1
        else:
            self.bad += 1
            self.msgs.append(f"  DIFERENTE em {onde}: esperado {esperado}, obtido {obtido}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("planilha")
    ap.add_argument("--gabarito", default=str(RAIZ / "Dados_Ficticios" / "Gabarito" / "esperado.json"))
    a = ap.parse_args()
    g = json.loads(Path(a.gabarito).read_text(encoding="utf-8"))
    wb = load_workbook(a.planilha, data_only=True)
    R = Rel()

    def aba(nome):
        if nome not in wb.sheetnames:
            R.faltou.append(nome)
            return None
        return wb[nome]

    ws = aba("Materiais")
    if ws:
        t = tabela(ws, ["Código", "Custo médio atual", "Variação vs cap. IV"])
        if t:
            for k, v in g["materiais"].items():
                R.cmp(f"Materiais {k} custo médio", v["custo_medio"], t[k]["Custo médio atual"], 0.0002)
                R.cmp(f"Materiais {k} variação", v["variacao"], t[k]["Variação vs cap. IV"], TOL_P)
    ws = aba("Calculadora")
    if ws:
        t = tabela(ws, ["Código", "Material", "Mão de obra", "Custos fixos rateados", "Custo total"])
        if t:
            for k, v in g["calculadora"].items():
                R.cmp(f"Calculadora {k} material", v["material"], t[k]["Material"])
                R.cmp(f"Calculadora {k} mão de obra", v["mao_de_obra"], t[k]["Mão de obra"])
                R.cmp(f"Calculadora {k} fixos", v["fixos"], t[k]["Custos fixos rateados"])
                R.cmp(f"Calculadora {k} custo total", v["custo_total"], t[k]["Custo total"])
        t = tabela(ws, ["Código", "Preço atual", "Margem real atual", "Preço sugerido", "Preço aplicado (com teto)", "Margem nova", "Situação"])
        if t:
            for k, v in g["calculadora"].items():
                R.cmp(f"Calculadora {k} margem real", v["margem_atual"], t[k]["Margem real atual"], TOL_P)
                R.cmp(f"Calculadora {k} preço sugerido", v["preco_sugerido"], t[k]["Preço sugerido"])
                R.cmp(f"Calculadora {k} preço aplicado", v["preco_aplicado"], t[k]["Preço aplicado (com teto)"])
                R.cmp(f"Calculadora {k} margem nova", v["margem_nova"], t[k]["Margem nova"], TOL_P)
                R.cmp(f"Calculadora {k} situação", v["status"], t[k]["Situação"])
    ws = aba("Ranking")
    if ws:
        t = tabela(ws, ["Código", "Unidades vendidas", "Receita", "Sobra estimada", "Posição (unidades)"])
        if t:
            for k, v in g["ranking"].items():
                R.cmp(f"Ranking {k} unidades", v["unidades"], t[k]["Unidades vendidas"], 0.01)
                R.cmp(f"Ranking {k} receita", v["receita"], t[k]["Receita"])
                R.cmp(f"Ranking {k} sobra", v["sobra_estimada"], t[k]["Sobra estimada"])
                R.cmp(f"Ranking {k} posição", v["posicao_unidades"], t[k]["Posição (unidades)"], 0.01)
    ws = aba("Origem_Vendas")
    if ws:
        t = tabela(ws, ["Canal", "Pedidos", "Unidades", "Receita", "% da receita", "Ticket médio", "Minutos investidos"])
        if t:
            for k, v in g["origem"].items():
                R.cmp(f"Origem {k} pedidos", v["pedidos"], t[k]["Pedidos"], 0.01)
                R.cmp(f"Origem {k} unidades", v["unidades"], t[k]["Unidades"], 0.01)
                R.cmp(f"Origem {k} receita", v["receita"], t[k]["Receita"])
                R.cmp(f"Origem {k} % da receita", v["pct_receita"], t[k]["% da receita"], TOL_P)
                R.cmp(f"Origem {k} ticket", v["ticket_medio"], t[k]["Ticket médio"])
                R.cmp(f"Origem {k} minutos", v["minutos"], t[k]["Minutos investidos"], 0.01)
        ad = g["antes_depois"]
        achou = False
        for r in range(1, ws.max_row + 1):
            rot = norm(ws.cell(r, 1).value)
            if rot.startswith("antes ("):
                achou = True
                R.cmp("Antes pedidos", ad["antes"]["pedidos"], ws.cell(r, 4).value, 0.01)
                R.cmp("Antes receita", ad["antes"]["receita"], ws.cell(r, 6).value)
            elif rot.startswith("depois ("):
                R.cmp("Depois pedidos", ad["depois"]["pedidos"], ws.cell(r, 4).value, 0.01)
                R.cmp("Depois receita", ad["depois"]["receita"], ws.cell(r, 6).value)
            elif rot.startswith("variacao da receita"):
                R.cmp("Variação da receita", ad["variacao_receita"], ws.cell(r, 6).value, TOL_P)
        if not achou:
            R.faltou.append("Origem_Vendas (bloco antes x depois)")
    ws = aba("Limite_MEI_2026")
    if ws:
        m = g["mei"]
        meses = {}
        for r in range(2, ws.max_row + 1):
            v = ws.cell(r, 1).value
            if isinstance(v, (datetime, date)):
                meses[f"{v.year}-{v.month:02d}"] = ws.cell(r, 2).value
        for k, v in m["por_mes"].items():
            R.cmp(f"MEI {k}", v, meses.get(k))
        rotulos = {norm(ws.cell(r, 1).value): ws.cell(r, 2).value for r in range(1, ws.max_row + 1)}
        R.cmp("MEI total 2025", m["total_2025"], rotulos.get("total de 2025"))
        R.cmp("MEI acumulado 2026", m["acumulado_2026_ate_24abr"], rotulos.get("acumulado de 2026 ate 24/04"))
        R.cmp("MEI projeção ritmo do ano", m["projecao_2026_ritmo_do_ano"], rotulos.get("projecao de 2026 no ritmo do ano"))
        R.cmp("MEI projeção estresse", m["projecao_2026_ritmo_dos_15_dias"],
              rotulos.get("projecao de 2026 no ritmo dos 15 dias (teste de estresse)"))
    ws = aba("Feedback")
    if ws:
        for r in range(1, ws.max_row + 1):
            if norm(ws.cell(r, 1).value) == "media":
                R.cmp("Feedback média antes", g["feedback"]["media_antes"], ws.cell(r, 2).value, 0.006)
                R.cmp("Feedback média depois", g["feedback"]["media_depois"], ws.cell(r, 3).value, 0.006)
    print(f"Conferências corretas: {R.ok} | divergências: {R.bad}")
    for msg in R.msgs[:40]:
        print(msg)
    if R.faltou:
        print("Abas/blocos não encontrados (ainda não construídos?): " + ", ".join(R.faltou))
    sys.exit(1 if R.bad else 0)


if __name__ == "__main__":
    main()
