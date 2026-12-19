"""Gera a planilha de REFERÊNCIA `Controle_Artesa.xlsx` (dados fictícios) em 12 versões incrementais.

Cada versão corresponde a um passo de Docs/COMO_CONSTRUIR_A_PLANILHA.md, então o histórico de commits da planilha
mostra a construção passo a passo. A versão 12 é a planilha completa.

Uso (na pasta do capítulo):
    python Src/construir_planilha.py --versao 12 --saida 02-Desenvolvimento/Controle_Artesa.xlsx
    python Src/construir_planilha.py --todas --saida-pasta ../_versoes_da_planilha

Versões:  1 abas e cadastros · 2 tabelas de-para · 3 caderno importado + fórmulas de limpeza · 4 erros de digitação
corrigidos · 5 Vendas, Entrada_Materiais e Despesas · 6 ficha técnica, estoque e alerta · 7 custo, lucro e margem ·
8 Financas · 9 Limite_MEI · 10 listas suspensas e proteção (etapa de migração completa) · 11 setembro e fiado ·
12 aba Analise (planilha completa).

As fórmulas são gravadas em inglês (padrão do arquivo .xlsx) e o Excel as mostra em português (PROCV, SOMASES...).
O arquivo sai SEM valores calculados: o Excel calcula ao abrir. Para o conferidor (Tests/conferir_planilha.py),
abra no Excel e salve (Ctrl + S) antes de conferir. Precisa do pacote openpyxl.
"""
import argparse
import csv
import sys
from datetime import date
from pathlib import Path

try:
    from openpyxl import Workbook
    from openpyxl.comments import Comment
    from openpyxl.formatting.rule import FormulaRule
    from openpyxl.styles import Alignment, Font, PatternFill, Protection
    from openpyxl.worksheet.datavalidation import DataValidation
except ImportError:
    sys.exit("Instale o openpyxl:  pip install openpyxl")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gerar_dados_brutos as G  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "Dados_Ficticios"
ULTIMA_LINHA = 1000          # linhas de lançamento já preparadas com fórmulas

COR_CAB = PatternFill("solid", fgColor="1F4E5F")
COR_ENTRADA = PatternFill("solid", fgColor="FFF2CC")   # amarelo: ela preenche
COR_AUTO = PatternFill("solid", fgColor="EDEDED")      # cinza: automático
COR_ALERTA = PatternFill("solid", fgColor="FFC7CE")
FONTE_CAB = Font(bold=True, color="FFFFFF")
FMT_DATA, FMT_MES, FMT_MOEDA, FMT_PCT = "dd/mm/yyyy", "mmm/yyyy", '"R$" #,##0.00', "0.0%"
FMT_NUM = "#,##0.###"

ABAS = ["LEIA-ME", "Produtos", "Materiais", "Ficha_Tecnica", "Entrada_Materiais", "Vendas", "Despesas", "Financas",
        "Limite_MEI", "Analise", "DePara_Produtos", "DePara_Materiais", "DePara_Despesas", "DePara_Pagamento",
        "Caderno_Vendas", "Caderno_Compras", "Caderno_Despesas"]
COR_ABA = {"Produtos": "5B9BD5", "Materiais": "5B9BD5", "Ficha_Tecnica": "5B9BD5", "Entrada_Materiais": "ED7D31",
           "Vendas": "ED7D31", "Despesas": "ED7D31", "Financas": "70AD47", "Limite_MEI": "70AD47", "Analise": "70AD47"}


def ler_csv(caminho):
    with open(caminho, newline="", encoding="utf-8-sig") as f:
        return list(csv.reader(f, delimiter=";"))


def num(x):
    x = float(x)
    return int(x) if x.is_integer() else x


def cabecalho(ws, titulos, linha=1):
    for j, t in enumerate(titulos, start=1):
        c = ws.cell(linha, j, t)
        c.fill, c.font = COR_CAB, FONTE_CAB
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[linha].height = 32


def larguras(ws, largs):
    for letra, w in largs.items():
        ws.column_dimensions[letra].width = w


def pintar(ws, colunas, fill, de=2, ate=None, fmt=None):
    ate = ate or ws.max_row
    for col in colunas:
        for r in range(de, ate + 1):
            c = ws[f"{col}{r}"]
            c.fill = fill
            if fmt and col in fmt:
                c.number_format = fmt[col]


def liberar(ws, colunas, de=2, ate=ULTIMA_LINHA):
    for col in colunas:
        for r in range(de, ate + 1):
            ws[f"{col}{r}"].protection = Protection(locked=False)


def proteger(ws):
    ws.protection.sheet = True
    ws.protection.formatCells = False
    ws.protection.formatColumns = False
    ws.protection.formatRows = False
    ws.protection.autoFilter = False


def registros():
    """Registros LIMPOS (iguais aos que as fórmulas de limpeza produzem a partir do caderno)."""
    _, compras, vendas, despesas = G.simular(42)
    recebidos_em_set = {v["pedido"] for v in vendas if v["data"] <= G.FIM_CADERNO and v["forma"] == "fiado"
                        and not v["pendente_sempre"] and G.FIM_CADERNO < v["pg_data"] <= G.FIM}
    return compras, vendas, despesas, recebidos_em_set


def construir(versao, saida):
    compras, vendas, despesas, recebidos_set = registros()
    wb = Workbook()
    wb.properties.creator = "Extensao_Artesa_Digital (dados ficticios)"
    ws0 = wb.active
    ws0.title = ABAS[0]
    folhas = {ABAS[0]: ws0}
    for nome in ABAS[1:]:
        if nome.startswith("DePara_") and versao < 2:
            continue
        if nome.startswith("Caderno_") and versao < 3:
            continue
        if nome == "Analise" and versao < 12:
            continue
        folhas[nome] = wb.create_sheet(nome)
    for nome, ws in folhas.items():
        if nome in COR_ABA:
            ws.sheet_properties.tabColor = COR_ABA[nome]
        elif nome.startswith(("DePara_", "Caderno_")):
            ws.sheet_properties.tabColor = "A6A6A6"
    fim = G.FIM if versao >= 11 else G.FIM_CADERNO
    vs = [v for v in vendas if v["data"] <= fim]
    cs = [c for c in compras if c["data"] <= fim]
    ds = [x for x in despesas if x["data"] <= fim]
    migradas = versao >= 5

    # ------------------------------------------------------------------ LEIA-ME
    ws = folhas["LEIA-ME"]
    linhas = [
        ("Controle Artesã (Ateliê Ponto Feito) — DADOS FICTÍCIOS", True),
        ("", False),
        ("Para que serve: controlar vendas, compras de material, despesas, estoque, custo e lucro por produto, e o limite anual do MEI.", False),
        ("Células AMARELAS: você preenche. Células CINZAS: são automáticas (não apague).", False),
        ("Uso diário: Vendas, Entrada_Materiais e Despesas. Resumos: Financas, Limite_MEI, Produtos, Materiais e Analise.", False),
        ("Abas auxiliares (no fim do arquivo): DePara_* e Caderno_*, usadas só na migração do caderno.", False),
        ("Todos os dados são fictícios (gerados por programa). Nenhuma pessoa ou negócio real.", False),
        ("O limite do MEI é de R$ 81.000,00 por ano (2025 e 2026). Acompanhe na aba Limite_MEI; nunca deixe de registrar uma venda.", False),
        ("As abas de lançamento e de resumo estão protegidas SEM senha (Revisão > Desproteger Planilha), para evitar apagar fórmulas sem querer.", False),
        (("Versão final 1.0: dados de janeiro a setembro de 2025." if versao >= 12 else f"Versão em construção (passo {versao} de 12) — veja Docs/COMO_CONSTRUIR_A_PLANILHA.md."), False),
    ]
    for i, (txt, negrito) in enumerate(linhas, start=1):
        c = ws.cell(i, 1, txt)
        c.font = Font(bold=negrito, size=14 if negrito else 11)
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 130

    # ------------------------------------------------------------------ cadastros (v1)
    ws = folhas["Produtos"]
    cabecalho(ws, ["Código", "Produto", "Categoria", "Preço de venda", "Tempo (min)", "Custo de materiais", "Lucro unitário",
                   "Margem", "Unidades vendidas", "Lucro total"])
    for i, (cod, nome, cat, preco, tempo) in enumerate(G.PRODUTOS, start=2):
        ws.append([cod, nome, cat, preco, tempo])
    pintar(ws, "ABCDE", COR_ENTRADA, 2, 15, {"D": FMT_MOEDA})
    pintar(ws, "FGHIJ", COR_AUTO, 2, 15, {"F": FMT_MOEDA, "G": FMT_MOEDA, "H": FMT_PCT, "I": "0", "J": FMT_MOEDA})
    larguras(ws, {"A": 9, "B": 34, "C": 13, "D": 14, "E": 11, "F": 16, "G": 14, "H": 10, "I": 12, "J": 14})
    ws.freeze_panes = "A2"

    ws = folhas["Materiais"]
    cabecalho(ws, ["Código", "Material", "Unidade", "Estoque mínimo", "Custo médio", "Comprado", "Consumido", "Estoque",
                   "Situação", "Total gasto"])
    for m in G.MATERIAIS:
        ws.append([m[0], m[1], m[2], num(m[5])])
    pintar(ws, "ABCD", COR_ENTRADA, 2, 12)
    pintar(ws, "EFGHIJ", COR_AUTO, 2, 12, {"E": FMT_MOEDA, "F": FMT_NUM, "G": FMT_NUM, "H": FMT_NUM, "J": FMT_MOEDA})
    larguras(ws, {"A": 9, "B": 30, "C": 10, "D": 11, "E": 12, "F": 11, "G": 11, "H": 10, "I": 12, "J": 13})
    ws.freeze_panes = "A2"

    ws = folhas["Ficha_Tecnica"]
    cabecalho(ws, ["Cód. produto", "Cód. material", "Qtd por unidade", "Custo da linha", "Unidades vendidas", "Consumo total"])
    for p, m, q in G.FICHA_TECNICA:
        ws.append([p, m, num(q)])
    pintar(ws, "ABC", COR_ENTRADA, 2, 31)
    pintar(ws, "DEF", COR_AUTO, 2, 31, {"D": FMT_MOEDA, "E": "0", "F": FMT_NUM})
    larguras(ws, {"A": 12, "B": 13, "C": 14, "D": 14, "E": 14, "F": 13})
    ws.freeze_panes = "A2"

    # ------------------------------------------------------------------ de-para (v2)
    if versao >= 2:
        for nome, arq, titulos in (("DePara_Produtos", "de_para_produtos.csv", ["descricao_no_caderno", "codigo_produto"]),
                                   ("DePara_Materiais", "de_para_materiais.csv", ["descricao_no_caderno", "codigo_material"]),
                                   ("DePara_Despesas", "de_para_despesas.csv", ["descricao_no_caderno", "categoria"]),
                                   ("DePara_Pagamento", "de_para_pagamento.csv", ["como_aparece_no_caderno", "forma_padrao"])):
            ws = folhas[nome]
            cabecalho(ws, titulos)
            for linha in ler_csv(DADOS / "Referencia" / arq)[1:]:
                ws.append(linha)
            larguras(ws, {"A": 34, "B": 22})
            ws.freeze_panes = "A2"

    # ------------------------------------------------------------------ caderno importado + limpeza (v3, v4)
    if versao >= 3:
        erros = {e["linha_no_arquivo"]: e["codigo_correto"] for e in G_gabarito()["caderno"]["erros_de_digitacao"]}
        ws = folhas["Caderno_Vendas"]
        cabecalho(ws, ["pedido", "data", "cliente", "descricao", "qtd", "valor", "pagamento", "obs", "data_ok", "cod_produto",
                       "qtd_ok", "forma_ok", "situacao_ok"])
        for i, l in enumerate(ler_csv(DADOS / "Raw" / "caderno_vendas_2025.csv")[1:], start=2):
            ws.append([l[0], l[1], l[2] or None, l[3], l[4] or None, l[5], l[6], l[7] or None,
                       f'=DATE(IF(LEN(B{i})=10,VALUE(RIGHT(B{i},4)),2025),VALUE(MID(B{i},4,2)),VALUE(LEFT(B{i},2)))',
                       f'=IFERROR(VLOOKUP(TRIM(D{i}),DePara_Produtos!$A:$B,2,FALSE),"ERRO")',
                       f'=IF(E{i}="",1,VALUE(E{i}))',
                       f'=IFERROR(VLOOKUP(TRIM(G{i}),DePara_Pagamento!$A:$B,2,FALSE),"ERRO")',
                       f'=IF(L{i}="fiado",IF(ISNUMBER(SEARCH("receb",H{i})),"pago","pendente"),"pago")'])
            ws[f"I{i}"].number_format = FMT_DATA
            if versao >= 4 and i in erros:
                ws[f"J{i}"] = erros[i]
                ws[f"J{i}"].fill = COR_ENTRADA
                ws[f"J{i}"].comment = Comment("Erro de digitação no caderno: código digitado à mão (Passo 6).", "Projeto")
        larguras(ws, {"A": 8, "B": 12, "C": 12, "D": 30, "E": 6, "F": 11, "G": 14, "H": 16, "I": 12, "J": 12, "K": 8, "L": 11, "M": 12})
        ws.freeze_panes = "A2"

        ws = folhas["Caderno_Compras"]
        cabecalho(ws, ["data", "material", "qtd", "valor", "fornecedor", "obs", "data_ok", "cod_material", "valor_ok"])
        c_cad = [c for c in compras if c["data"] <= G.FIM_CADERNO]
        for i, (l, c) in enumerate(zip(ler_csv(DADOS / "Raw" / "caderno_compras_2025.csv")[1:], c_cad), start=2):
            ws.append([l[0], l[1], l[2], l[3], l[4], l[5] or None,
                       f'=DATE(IF(LEN(A{i})=10,VALUE(RIGHT(A{i},4)),2025),VALUE(MID(A{i},4,2)),VALUE(LEFT(A{i},2)))',
                       f'=IFERROR(VLOOKUP(TRIM(B{i}),DePara_Materiais!$A:$B,2,FALSE),"ERRO")', c["valor"]])
            ws[f"G{i}"].number_format = FMT_DATA
            ws[f"I{i}"].number_format = FMT_MOEDA
        ws["I1"].comment = Comment("Valor já convertido em número (os valores ficam como texto no caderno). No Excel do Brasil: "
                                   '=VALOR(SUBSTITUIR(SUBSTITUIR(D2;"R$";"");" ";""))', "Projeto")
        larguras(ws, {"A": 12, "B": 24, "C": 6, "D": 12, "E": 20, "F": 6, "G": 12, "H": 13, "I": 12})
        ws.freeze_panes = "A2"

        ws = folhas["Caderno_Despesas"]
        cabecalho(ws, ["data", "descricao", "valor", "data_ok", "categoria", "valor_ok"])
        d_cad = [x for x in despesas if x["data"] <= G.FIM_CADERNO]
        for i, (l, x) in enumerate(zip(ler_csv(DADOS / "Raw" / "caderno_despesas_2025.csv")[1:], d_cad), start=2):
            ws.append([l[0], l[1], l[2],
                       f'=DATE(IF(LEN(A{i})=10,VALUE(RIGHT(A{i},4)),2025),VALUE(MID(A{i},4,2)),VALUE(LEFT(A{i},2)))',
                       f'=IFERROR(VLOOKUP(TRIM(B{i}),DePara_Despesas!$A:$B,2,FALSE),"ERRO")', x["valor"]])
            ws[f"D{i}"].number_format = FMT_DATA
            ws[f"F{i}"].number_format = FMT_MOEDA
        ws["F1"].comment = Comment("Valor já convertido em número. No Excel do Brasil: "
                                   '=VALOR(SUBSTITUIR(SUBSTITUIR(C2;"R$";"");" ";""))', "Projeto")
        larguras(ws, {"A": 12, "B": 24, "C": 12, "D": 12, "E": 20, "F": 12})
        ws.freeze_panes = "A2"

    # ------------------------------------------------------------------ lançamentos (v5)
    ws = folhas["Vendas"]
    cabecalho(ws, ["Pedido", "Data", "Mês", "Cód. produto", "Produto", "Qtd", "Preço unitário", "Total",
                   "Forma de pagamento", "Situação", "Cliente"])
    ws_e = folhas["Entrada_Materiais"]
    cabecalho(ws_e, ["Data", "Mês", "Cód. material", "Material", "Qtd", "Valor total", "Custo unitário", "Fornecedor"])
    ws_d = folhas["Despesas"]
    cabecalho(ws_d, ["Data", "Mês", "Categoria", "Descrição", "Valor"])
    if migradas:
        for i, v in enumerate(vs, start=2):
            sit = G.situacao_em(v, fim)
            if versao >= 11 and v["pedido"] in recebidos_set:
                sit = "pago"
            ws.cell(i, 1, v["pedido"]); ws.cell(i, 2, v["data"]); ws.cell(i, 4, v["cod"]); ws.cell(i, 6, v["qtd"])
            ws.cell(i, 9, v["forma"]); ws.cell(i, 10, sit); ws.cell(i, 11, v["cliente"])
        for i, c in enumerate(cs, start=2):
            ws_e.cell(i, 1, c["data"]); ws_e.cell(i, 3, c["material"]); ws_e.cell(i, 5, num(c["qtd"]))
            ws_e.cell(i, 6, c["valor"]); ws_e.cell(i, 8, c["fornecedor"])
        for i, x in enumerate(ds, start=2):
            ws_d.cell(i, 1, x["data"]); ws_d.cell(i, 3, x["categoria"])
            ws_d.cell(i, 4, G.VARIANTES_DESPESAS[x["categoria"]][0]); ws_d.cell(i, 5, x["valor"])
        for r in range(2, ULTIMA_LINHA + 1):
            ws[f"C{r}"] = f'=IF(B{r}="","",DATE(YEAR(B{r}),MONTH(B{r}),1))'
            ws[f"E{r}"] = f'=IF(D{r}="","",IFERROR(VLOOKUP(D{r},Produtos!$A:$D,2,FALSE),"código?"))'
            ws[f"G{r}"] = f'=IF(D{r}="","",IFERROR(VLOOKUP(D{r},Produtos!$A:$D,4,FALSE),0))'
            ws[f"H{r}"] = f'=IF(D{r}="","",F{r}*G{r})'
            ws_e[f"B{r}"] = f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))'
            ws_e[f"D{r}"] = f'=IF(C{r}="","",IFERROR(VLOOKUP(C{r},Materiais!$A:$B,2,FALSE),"código?"))'
            ws_e[f"G{r}"] = f'=IF(N(E{r})>0,F{r}/E{r},"")'
            ws_d[f"B{r}"] = f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))'
    pintar(ws, "ABDFIJK", COR_ENTRADA, 2, ULTIMA_LINHA, {"B": FMT_DATA})
    pintar(ws, "CEGH", COR_AUTO, 2, ULTIMA_LINHA, {"C": FMT_MES, "G": FMT_MOEDA, "H": FMT_MOEDA})
    larguras(ws, {"A": 9, "B": 12, "C": 11, "D": 12, "E": 32, "F": 6, "G": 13, "H": 13, "I": 18, "J": 11, "K": 14})
    pintar(ws_e, "ACEFH", COR_ENTRADA, 2, ULTIMA_LINHA, {"A": FMT_DATA, "F": FMT_MOEDA})
    pintar(ws_e, "BDG", COR_AUTO, 2, ULTIMA_LINHA, {"B": FMT_MES, "G": FMT_MOEDA})
    larguras(ws_e, {"A": 12, "B": 11, "C": 13, "D": 30, "E": 8, "F": 13, "G": 14, "H": 20})
    pintar(ws_d, "ACDE", COR_ENTRADA, 2, ULTIMA_LINHA, {"A": FMT_DATA, "E": FMT_MOEDA})
    pintar(ws_d, "B", COR_AUTO, 2, ULTIMA_LINHA, {"B": FMT_MES})
    larguras(ws_d, {"A": 12, "B": 11, "C": 22, "D": 42, "E": 12})
    for w in (ws, ws_e, ws_d):
        w.freeze_panes = "A2"

    # ------------------------------------------------------------------ ficha técnica, estoque e alerta (v6)
    if versao >= 6:
        wf, wm = folhas["Ficha_Tecnica"], folhas["Materiais"]
        for i in range(2, 32):
            wf[f"D{i}"] = f'=C{i}*IFERROR(VLOOKUP(B{i},Materiais!$A:$E,5,FALSE),0)'
            wf[f"E{i}"] = f'=SUMIF(Vendas!$D:$D,A{i},Vendas!$F:$F)'
            wf[f"F{i}"] = f'=C{i}*E{i}'
        for i in range(2, 13):
            wm[f"E{i}"] = (f'=IFERROR(SUMIF(Entrada_Materiais!$C:$C,$A{i},Entrada_Materiais!$F:$F)/'
                           f'SUMIF(Entrada_Materiais!$C:$C,$A{i},Entrada_Materiais!$E:$E),0)')
            wm[f"F{i}"] = f'=SUMIF(Entrada_Materiais!$C:$C,$A{i},Entrada_Materiais!$E:$E)'
            wm[f"G{i}"] = f'=SUMIF(Ficha_Tecnica!$B:$B,$A{i},Ficha_Tecnica!$F:$F)'
            wm[f"H{i}"] = f'=F{i}-G{i}'
            wm[f"I{i}"] = f'=IF(H{i}<D{i},"COMPRAR","OK")'
            wm[f"J{i}"] = f'=SUMIF(Entrada_Materiais!$C:$C,$A{i},Entrada_Materiais!$F:$F)'
        wm.conditional_formatting.add("A2:J12", FormulaRule(formula=['$I2="COMPRAR"'], fill=COR_ALERTA,
                                                            font=Font(color="9C0006", bold=True)))

    # ------------------------------------------------------------------ custo, lucro e margem (v7)
    if versao >= 7:
        wp = folhas["Produtos"]
        for i in range(2, 16):
            wp[f"F{i}"] = f'=SUMIF(Ficha_Tecnica!$A:$A,$A{i},Ficha_Tecnica!$D:$D)'
            wp[f"G{i}"] = f'=D{i}-F{i}'
            wp[f"H{i}"] = f'=IF(D{i}>0,G{i}/D{i},0)'
            wp[f"I{i}"] = f'=SUMIF(Vendas!$D:$D,$A{i},Vendas!$F:$F)'
            wp[f"J{i}"] = f'=I{i}*G{i}'

    # ------------------------------------------------------------------ Financas (v8)
    ws = folhas["Financas"]
    cabecalho(ws, ["Mês", "Receita bruta", "Recebido", "A receber", "Compras de material", "Despesas", "Resultado de caixa"])
    if versao >= 8:
        for i in range(2, 14):
            ws[f"A{i}"] = "=DATE(2025,1,1)" if i == 2 else f"=DATE(YEAR(A{i-1}),MONTH(A{i-1})+1,1)"
            ws[f"B{i}"] = f'=SUMIFS(Vendas!$H:$H,Vendas!$C:$C,$A{i})'
            ws[f"C{i}"] = f'=SUMIFS(Vendas!$H:$H,Vendas!$C:$C,$A{i},Vendas!$J:$J,"pago")'
            ws[f"D{i}"] = f'=B{i}-C{i}'
            ws[f"E{i}"] = f'=SUMIFS(Entrada_Materiais!$F:$F,Entrada_Materiais!$B:$B,$A{i})'
            ws[f"F{i}"] = f'=SUMIFS(Despesas!$E:$E,Despesas!$B:$B,$A{i})'
            ws[f"G{i}"] = f'=C{i}-E{i}-F{i}'
        ws["A14"] = "Total"
        for col in "BCDEFG":
            ws[f"{col}14"] = f"=SUM({col}2:{col}13)"
        for col in "ABCDEFG":
            ws[f"{col}14"].font = Font(bold=True)
        pintar(ws, "ABCDEFG", COR_AUTO, 2, 14, {"A": FMT_MES, **{c: FMT_MOEDA for c in "BCDEFG"}})
    larguras(ws, {"A": 12, "B": 15, "C": 15, "D": 14, "E": 20, "F": 14, "G": 18})
    ws.freeze_panes = "A2"

    # ------------------------------------------------------------------ Limite_MEI (v9)
    ws = folhas["Limite_MEI"]
    ws["A1"] = "Controle do limite anual do MEI"
    ws["A1"].font = Font(bold=True, size=14)
    if versao >= 9:
        ws["A3"], ws["B3"] = "Limite anual do MEI (R$)", 81000
        ws["A4"], ws["B4"] = "Com tolerância de 20% (R$)", "=B3*1.2"
        ws["A5"], ws["B5"] = "Média mensal de referência (R$)", "=B3/12"
        for r in (3, 4, 5):
            ws[f"B{r}"].number_format = FMT_MOEDA
        ws["B3"].fill = COR_ENTRADA
        ws["B4"].fill = ws["B5"].fill = COR_AUTO
    cabecalho(ws, ["Mês", "Receita bruta", "Acumulado", "% do limite", "Situação"], linha=7)
    if versao >= 9:
        for k in range(12):
            i = 8 + k
            ws[f"A{i}"] = "=DATE(2025,1,1)" if k == 0 else f"=DATE(YEAR(A{i-1}),MONTH(A{i-1})+1,1)"
            ws[f"B{i}"] = f'=SUMIFS(Vendas!$H:$H,Vendas!$C:$C,$A{i})'
            ws[f"C{i}"] = f'=SUM($B$8:B{i})'
            ws[f"D{i}"] = f'=C{i}/$B$3'
            ws[f"E{i}"] = (f'=IF(D{i}>1.2,"DESENQUADRAMENTO (acima de 20%)",IF(D{i}>1,"ACIMA DO LIMITE (DAS complementar)",'
                           f'IF(D{i}>=0.9,"ATENÇÃO (90% ou mais)",IF(D{i}>=0.7,"CUIDADO (70% ou mais)","OK"))))')
        pintar(ws, "ABCDE", COR_AUTO, 8, 19, {"A": FMT_MES, "B": FMT_MOEDA, "C": FMT_MOEDA, "D": "0.00%"})
        resumo = [("Receita acumulada no ano", "=C19", FMT_MOEDA), ("Meses com vendas", '=COUNTIF(B8:B19,">0")', "0"),
                  ("Projeção para o ano (média x 12)", "=IF(B22>0,B21/B22*12,0)", FMT_MOEDA),
                  ("% do limite projetado", "=B23/B3", "0.0%"),
                  ("Quanto ainda posso vender até dezembro", "=B3-B21", FMT_MOEDA),
                  ("Média mensal que ainda posso vender", "=IF(12-B22>0,B25/(12-B22),0)", FMT_MOEDA)]
        for k, (rot, f, fmt) in enumerate(resumo):
            ws[f"A{21+k}"], ws[f"B{21+k}"] = rot, f
            ws[f"B{21+k}"].number_format = fmt
            ws[f"B{21+k}"].fill = COR_AUTO
        ws["A28"] = "Esta aba serve para ACOMPANHAR o limite. Registre todas as vendas; em caso de dúvida, procure o Sebrae ou um contador."
        ws["A28"].font = Font(bold=True, color="9C0006")
        ws["A29"] = "Limite de R$ 81.000,00 em 2025 e 2026. Pela Lei Complementar 238/2026, passa a R$ 110.000,00 em 2027 (altere a célula B3)."
        regras = [("$D8>1", "FFC7CE", "9C0006"), ("$D8>=0.9", "F8CBAD", "833C0B"), ("$D8>=0.7", "FFEB9C", "7F6000"), ("$D8<0.7", "C6EFCE", "006100")]
        for formula, fundo, texto in regras:
            ws.conditional_formatting.add("D8:E19", FormulaRule(formula=[formula], stopIfTrue=True,
                                                                fill=PatternFill("solid", bgColor=fundo, fgColor=fundo),
                                                                font=Font(color=texto)))
    larguras(ws, {"A": 42, "B": 17, "C": 15, "D": 13, "E": 40})

    # ------------------------------------------------------------------ listas suspensas e proteção (v10)
    if versao >= 10:
        def lista(ws_, intervalo, formula, titulo, msg):
            dv = DataValidation(type="list", formula1=formula, allow_blank=True, showErrorMessage=True,
                                errorTitle=titulo, error=msg, showInputMessage=True, promptTitle=titulo, prompt=msg)
            ws_.add_data_validation(dv)
            dv.add(intervalo)
        lista(folhas["Vendas"], f"D2:D{ULTIMA_LINHA}", "=Produtos!$A$2:$A$15", "Código do produto", "Escolha o código na lista (P01 a P14).")
        lista(folhas["Vendas"], f"I2:I{ULTIMA_LINHA}", '"pix,dinheiro,cartao,fiado"', "Forma de pagamento", "Escolha: pix, dinheiro, cartao ou fiado.")
        lista(folhas["Vendas"], f"J2:J{ULTIMA_LINHA}", '"pago,pendente"', "Situação", "Escolha: pago ou pendente.")
        lista(folhas["Entrada_Materiais"], f"C2:C{ULTIMA_LINHA}", "=Materiais!$A$2:$A$12", "Código do material", "Escolha o código na lista (M01 a M11).")
        lista(folhas["Despesas"], f"C2:C{ULTIMA_LINHA}",
              '"Feira,Internet e celular,Entrega,Embalagem,Divulgação,DAS MEI,Taxa de maquininha"', "Categoria", "Escolha a categoria na lista.")
        liberar(folhas["Vendas"], "ABDFIJK")
        liberar(folhas["Entrada_Materiais"], "ACEFH")
        liberar(folhas["Despesas"], "ACDE")
        ws = folhas["Limite_MEI"]
        ws["B3"].protection = Protection(locked=False)
        for nome in ("Vendas", "Entrada_Materiais", "Despesas", "Financas", "Limite_MEI"):
            proteger(folhas[nome])

    # ------------------------------------------------------------------ Analise (v12)
    if versao >= 12:
        ws = folhas["Analise"]
        cabecalho(ws, ["Posição", "Lucro total", "Produto", "", "Posição", "Total gasto", "Material", "% das compras"])
        for k in range(1, 6):
            r = k + 1
            ws[f"A{r}"], ws[f"E{r}"] = k, k
            ws[f"B{r}"] = f'=LARGE(Produtos!$J$2:$J$15,A{r})'
            ws[f"C{r}"] = f'=INDEX(Produtos!$B$2:$B$15,MATCH(B{r},Produtos!$J$2:$J$15,0))'
            ws[f"F{r}"] = f'=LARGE(Materiais!$J$2:$J$12,E{r})'
            ws[f"G{r}"] = f'=INDEX(Materiais!$B$2:$B$12,MATCH(F{r},Materiais!$J$2:$J$12,0))'
            ws[f"H{r}"] = f'=F{r}/SUM(Materiais!$J$2:$J$12)'
        pintar(ws, "ABCEFGH", COR_AUTO, 2, 6, {"B": FMT_MOEDA, "F": FMT_MOEDA, "H": FMT_PCT})
        ws["A8"] = "Lucro = preço de venda menos o custo dos materiais (o tempo de trabalho não entra nesta conta)."
        ws["A8"].font = Font(italic=True)
        larguras(ws, {"A": 9, "B": 14, "C": 32, "D": 3, "E": 9, "F": 14, "G": 30, "H": 15})
        proteger(ws)

    wb.calculation.fullCalcOnLoad = True
    Path(saida).parent.mkdir(parents=True, exist_ok=True)
    wb.save(saida)
    return saida


_GAB = {}


def G_gabarito():
    import json
    if not _GAB:
        _GAB.update(json.loads((DADOS / "Gabarito" / "esperado.json").read_text(encoding="utf-8")))
    return _GAB


NOMES_VERSAO = {1: "v01_cadastros", 2: "v02_de_para", 3: "v03_caderno_e_limpeza", 4: "v04_erros_corrigidos",
                5: "v05_vendas_compras_despesas", 6: "v06_estoque_e_alerta", 7: "v07_custo_lucro_margem",
                8: "v08_financas", 9: "v09_limite_mei", 10: "v10_listas_e_protecao", 11: "v11_setembro_e_fiado",
                12: "v12_analise_completa"}


def main():
    ap = argparse.ArgumentParser(description="Gera a planilha de referência Controle_Artesa.xlsx (fictícia).")
    ap.add_argument("--versao", type=int, choices=range(1, 13), default=12)
    ap.add_argument("--saida", default=str(RAIZ / "02-Desenvolvimento" / "Controle_Artesa.xlsx"))
    ap.add_argument("--todas", action="store_true", help="gera as 12 versões em --saida-pasta")
    ap.add_argument("--saida-pasta", default=str(RAIZ.parent.parent / "_versoes_da_planilha"))
    a = ap.parse_args()
    if a.todas:
        for v in range(1, 13):
            print(construir(v, Path(a.saida_pasta) / f"{NOMES_VERSAO[v]}.xlsx"))
    else:
        print(construir(a.versao, a.saida))


if __name__ == "__main__":
    main()
