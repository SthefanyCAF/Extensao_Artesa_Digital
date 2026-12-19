"""Confere a SUA planilha Excel com os números esperados (gabarito) deste projeto.

Uso (na raiz do projeto):
    python Tests/conferir_planilha.py 02-Desenvolvimento/Controle_Artesa.xlsx --etapa migracao
    python Tests/conferir_planilha.py 02-Desenvolvimento/Controle_Artesa.xlsx --etapa acompanhamento

--etapa migracao        planilha com o histórico do caderno (jan a ago) já digitado/importado
--etapa acompanhamento  planilha com setembro incluído e os recebimentos de fiado atualizados

O programa lê os VALORES guardados pelo Excel (salve o arquivo no Excel antes de conferir) e compara
com Dados_Ficticios/Gabarito/esperado.json. Ele procura as abas e os títulos de coluna pelo NOME, então use exatamente
os nomes do PASSO_A_PASSO. Precisa do pacote openpyxl (pip install openpyxl).
"""
import argparse
import json
import sys
import unicodedata
from datetime import date, datetime
from pathlib import Path

try:
    from openpyxl import load_workbook
    from openpyxl.utils.datetime import from_excel
except ImportError:
    sys.exit("Instale o openpyxl:  pip install openpyxl")

RAIZ = Path(__file__).resolve().parent.parent
TOL_DINHEIRO, TOL_RAZAO, TOL_QTD = 0.011, 0.0002, 0.0011


def norm(x):
    s = unicodedata.normalize("NFKD", str(x if x is not None else "")).encode("ascii", "ignore").decode()
    return s.strip().lower()


def achar_cabecalho(ws, rotulos, max_linhas=30):
    """Devolve (linha, {rótulo: coluna}) da primeira linha que contém TODOS os rótulos."""
    alvo = {norm(r): r for r in rotulos}
    for linha in range(1, max_linhas + 1):
        achados = {}
        for col in range(1, ws.max_column + 1):
            v = norm(ws.cell(linha, col).value)
            if v in alvo:
                achados[alvo[v]] = col
        if len(achados) == len(alvo):
            return linha, achados
    return None, None


def chave_mes(v):
    if isinstance(v, (int, float)) and 30000 < v < 80000:   # data que veio como número de série do Excel
        v = from_excel(v)
    if isinstance(v, (datetime, date)):
        return f"{v.year}-{v.month:02d}"
    s = str(v or "").strip()
    return s[:7] if len(s) >= 7 and s[4] == "-" else s


class Relatorio:
    def __init__(self):
        self.ok = self.erro = 0

    def comparar(self, rotulo, esperado, obtido, tol):
        if isinstance(esperado, str):
            bom = norm(obtido) == norm(esperado)
        else:
            try:
                bom = abs(float(obtido) - float(esperado)) <= tol
            except (TypeError, ValueError):
                bom = False
        if bom:
            self.ok += 1
        else:
            self.erro += 1
            print(f"  DIVERGE  {rotulo}: esperado {esperado} | na planilha {obtido}")


def conferir(caminho, etapa):
    g = json.loads((RAIZ / "Dados_Ficticios" / "Gabarito" / "esperado.json").read_text(encoding="utf-8"))
    e = g["etapas"][etapa]
    wb = load_workbook(caminho, data_only=True)
    r = Relatorio()

    def aba(nome):
        for n in wb.sheetnames:
            if norm(n) == norm(nome):
                return wb[n]
        print(f"  NÃO ENCONTREI a aba '{nome}'. Abas da planilha: {wb.sheetnames}")
        r.erro += 1
        return None

    # ---------------- Financas
    ws = aba("Financas")
    if ws:
        rot = ["Mês", "Receita bruta", "Recebido", "A receber", "Compras de material", "Despesas", "Resultado de caixa"]
        linha, col = achar_cabecalho(ws, rot)
        if not linha:
            print("  NÃO ENCONTREI os títulos da aba Financas:", rot); r.erro += 1
        else:
            por_mes = {chave_mes(ws.cell(l, col["Mês"]).value): l for l in range(linha + 1, ws.max_row + 1)}
            campos = {"Receita bruta": "receita_bruta", "Recebido": "recebido", "A receber": "a_receber",
                      "Compras de material": "compras", "Despesas": "despesas", "Resultado de caixa": "resultado_caixa"}
            for mes, dados in e["meses"].items():
                l = por_mes.get(mes)
                if not l:
                    print(f"  NÃO ENCONTREI o mês {mes} na aba Financas"); r.erro += 1; continue
                for rot_col, chave in campos.items():
                    r.comparar(f"Financas {mes} {rot_col}", dados[chave], ws.cell(l, col[rot_col]).value, TOL_DINHEIRO)

    # ---------------- Materiais
    ws = aba("Materiais")
    if ws:
        rot = ["Código", "Custo médio", "Comprado", "Consumido", "Estoque", "Situação", "Total gasto"]
        linha, col = achar_cabecalho(ws, rot)
        if not linha:
            print("  NÃO ENCONTREI os títulos da aba Materiais:", rot); r.erro += 1
        else:
            por_cod = {str(ws.cell(l, col["Código"]).value).strip(): l for l in range(linha + 1, ws.max_row + 1)}
            gastos = {}
            for cod, d in e["materiais"].items():
                l = por_cod.get(cod)
                if not l:
                    print(f"  NÃO ENCONTREI o material {cod}"); r.erro += 1; continue
                r.comparar(f"Materiais {cod} Comprado", d["comprado"], ws.cell(l, col["Comprado"]).value, TOL_QTD)
                r.comparar(f"Materiais {cod} Consumido", d["consumido"], ws.cell(l, col["Consumido"]).value, TOL_QTD)
                r.comparar(f"Materiais {cod} Estoque", d["estoque"], ws.cell(l, col["Estoque"]).value, TOL_QTD)
                r.comparar(f"Materiais {cod} Custo médio", d["custo_medio"], ws.cell(l, col["Custo médio"]).value, 0.0006)
                r.comparar(f"Materiais {cod} Situação", d["situacao"], ws.cell(l, col["Situação"]).value, 0)
                gastos[cod] = ws.cell(l, col["Total gasto"]).value or 0
            top = sorted(gastos, key=lambda c: -float(gastos[c]))[:5]
            r.comparar("Top 5 materiais por gasto", ",".join(e["top5_materiais_gasto"]), ",".join(top), 0)

    # ---------------- Produtos
    ws = aba("Produtos")
    if ws:
        rot = ["Código", "Custo de materiais", "Lucro unitário", "Margem", "Unidades vendidas", "Lucro total"]
        linha, col = achar_cabecalho(ws, rot)
        if not linha:
            print("  NÃO ENCONTREI os títulos da aba Produtos:", rot); r.erro += 1
        else:
            por_cod = {str(ws.cell(l, col["Código"]).value).strip(): l for l in range(linha + 1, ws.max_row + 1)}
            lucros = {}
            for cod, d in e["produtos"].items():
                l = por_cod.get(cod)
                if not l:
                    print(f"  NÃO ENCONTREI o produto {cod}"); r.erro += 1; continue
                r.comparar(f"Produtos {cod} Custo de materiais", d["custo_materiais"], ws.cell(l, col["Custo de materiais"]).value, 0.006)
                r.comparar(f"Produtos {cod} Lucro unitário", d["lucro_unitario"], ws.cell(l, col["Lucro unitário"]).value, 0.006)
                r.comparar(f"Produtos {cod} Margem", d["margem"], ws.cell(l, col["Margem"]).value, TOL_RAZAO)
                r.comparar(f"Produtos {cod} Unidades vendidas", d["unidades_vendidas"], ws.cell(l, col["Unidades vendidas"]).value, 0.001)
                r.comparar(f"Produtos {cod} Lucro total", d["lucro_total"], ws.cell(l, col["Lucro total"]).value, TOL_DINHEIRO)
                lucros[cod] = ws.cell(l, col["Lucro total"]).value or 0
            top = sorted(lucros, key=lambda c: -float(lucros[c]))[:5]
            r.comparar("Top 5 produtos por lucro total", ",".join(e["top5_produtos_lucro_total"]), ",".join(top), 0)

    # ---------------- Limite_MEI
    ws = aba("Limite_MEI")
    if ws:
        rot = ["Mês", "Receita bruta", "Acumulado", "% do limite"]
        linha, col = achar_cabecalho(ws, rot)
        if not linha:
            print("  NÃO ENCONTREI os títulos da aba Limite_MEI:", rot); r.erro += 1
        else:
            por_mes = {chave_mes(ws.cell(l, col["Mês"]).value): l for l in range(linha + 1, ws.max_row + 1)}
            for mes, d in e["mei"].items():
                l = por_mes.get(mes)
                if not l:
                    print(f"  NÃO ENCONTREI o mês {mes} na aba Limite_MEI"); r.erro += 1; continue
                r.comparar(f"Limite_MEI {mes} Acumulado", d["acumulado"], ws.cell(l, col["Acumulado"]).value, TOL_DINHEIRO)
                r.comparar(f"Limite_MEI {mes} % do limite", d["pct_limite"], ws.cell(l, col["% do limite"]).value, TOL_RAZAO)

    print(f"\nEtapa '{etapa}': {r.ok} conferências corretas, {r.erro} divergências.")
    if r.erro == 0:
        print("Tudo certo: a planilha bate com o gabarito.")
    return r.erro


def main():
    ap = argparse.ArgumentParser(description="Confere a planilha com o gabarito.")
    ap.add_argument("planilha")
    ap.add_argument("--etapa", choices=["migracao", "acompanhamento"], default="migracao")
    a = ap.parse_args()
    sys.exit(1 if conferir(a.planilha, a.etapa) else 0)


if __name__ == "__main__":
    main()
