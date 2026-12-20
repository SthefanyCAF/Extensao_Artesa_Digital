"""Gera a planilha de REFERÊNCIA `Precificacao_Artesa.xlsx` (dados fictícios) em 11 versões incrementais.

Cada versão corresponde a um passo de Docs/COMO_CONSTRUIR_A_PLANILHA_V.md; a versão 11 é a planilha completa.

Uso (na pasta do capítulo):
    python Src/construir_planilha_v.py --versao 11 --saida 02-Precificacao/Precificacao_Artesa.xlsx
    python Src/construir_planilha_v.py --todas --saida-pasta ../_versoes_planilha_v

Versões:  1 parâmetros e cadastros · 2 compras e custo atual dos materiais · 3 ficha técnica · 4 custos na Calculadora ·
5 preço sugerido, preço aplicado e margem · 6 Simulador de peça · 7 histórico de vendas e Ranking ·
8 vendas com origem e tempo por canal · 9 Origem_Vendas (resumo, gráfico, antes x depois) · 10 Limite_MEI_2026 ·
11 Feedback, Indicadores, listas suspensas e proteção.

As fórmulas são gravadas em inglês (padrão do arquivo .xlsx) e o Excel as mostra em português (PROCV, SOMASES...).
O arquivo sai SEM valores calculados: o Excel calcula ao abrir. Precisa do pacote openpyxl.
"""
import argparse
import csv
import sys
from datetime import date, datetime
from pathlib import Path

try:
    from openpyxl import Workbook
    from openpyxl.chart import BarChart, Reference
    from openpyxl.formatting.rule import FormulaRule
    from openpyxl.styles import Alignment, Font, PatternFill, Protection
    from openpyxl.worksheet.datavalidation import DataValidation
except ImportError:
    sys.exit("Instale o openpyxl:  pip install openpyxl")

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(RAIZ.parent / "01-Projeto_IV_Excel" / "Src"))
import gerar_dados_v as V  # noqa: E402
import gerar_dados_brutos as G4  # noqa: E402

DADOS = RAIZ / "Dados_Ficticios"
COR_CAB = PatternFill("solid", fgColor="1F4E5F")
COR_ENTRADA = PatternFill("solid", fgColor="FFF2CC")
COR_AUTO = PatternFill("solid", fgColor="EDEDED")
COR_ALERTA = PatternFill("solid", fgColor="FFC7CE")
COR_OK = PatternFill("solid", fgColor="C6EFCE")
FONTE_CAB = Font(bold=True, color="FFFFFF")
FMT_DATA, FMT_MES, FMT_MOEDA, FMT_PCT = "dd/mm/yyyy", "mmm/yyyy", '"R$" #,##0.00', "0.0%"
LIN = 400   # linhas preparadas para lançamentos (vendas, tempo)

ABAS = ["LEIA-ME", "Parametros", "Produtos", "Materiais", "Ficha_Tecnica", "Calculadora", "Simulador", "Ranking",
        "Origem_Vendas", "Limite_MEI_2026", "Indicadores", "Feedback", "Vendas_Hist", "Compras_Hist", "Vendas_Origem",
        "Tempo_Canais"]
CORES = {"Parametros": "5B9BD5", "Produtos": "5B9BD5", "Materiais": "5B9BD5", "Ficha_Tecnica": "5B9BD5",
         "Calculadora": "70AD47", "Simulador": "70AD47", "Ranking": "70AD47", "Origem_Vendas": "70AD47",
         "Limite_MEI_2026": "70AD47", "Indicadores": "70AD47", "Feedback": "ED7D31", "Vendas_Hist": "ED7D31",
         "Compras_Hist": "ED7D31", "Vendas_Origem": "ED7D31", "Tempo_Canais": "ED7D31"}
CRIA_NA_VERSAO = {"Parametros": 1, "Produtos": 1, "Materiais": 1, "Compras_Hist": 2, "Ficha_Tecnica": 3, "Calculadora": 4,
                  "Simulador": 6, "Vendas_Hist": 7, "Ranking": 7, "Vendas_Origem": 8, "Tempo_Canais": 8, "Origem_Vendas": 9,
                  "Limite_MEI_2026": 10, "Feedback": 11, "Indicadores": 11}
# Parametros: B2 valor_hora, B3 margem, B4 taxa, B5 horas, B6 embalagem, B7 teto, B8 limite do MEI, B15 fixo por hora
P_HORA, P_MARG, P_TAXA, P_HORAS, P_EMB, P_TETO, P_LIM, P_FIXOH = ("Parametros!$B$2", "Parametros!$B$3", "Parametros!$B$4",
                                                                 "Parametros!$B$5", "Parametros!$B$6", "Parametros!$B$7",
                                                                 "Parametros!$B$8", "Parametros!$B$15")


def ler_csv(caminho):
    with open(caminho, newline="", encoding="utf-8-sig") as f:
        return list(csv.reader(f, delimiter=";"))[1:]


def n(txt):
    return float(str(txt).replace(",", "."))


def dnum(txt):
    d, m, a = txt.split("/")
    return date(int(a), int(m), int(d))


def cab(ws, titulos, linha=1):
    for j, t in enumerate(titulos, start=1):
        c = ws.cell(linha, j, t)
        c.fill, c.font = COR_CAB, FONTE_CAB
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[linha].height = 32


def larg(ws, d):
    for k, w in d.items():
        ws.column_dimensions[k].width = w


def pint(ws, cols, fill, de, ate, fmt=None):
    for col in cols:
        for r in range(de, ate + 1):
            c = ws[f"{col}{r}"]
            c.fill = fill
            if fmt and col in fmt:
                c.number_format = fmt[col]


def receita_mensal_iv():
    """Receita bruta de jan a set/2025 (capítulo IV), mês a mês."""
    g = G4.gabarito_etapa(*(lambda r: (r[2], r[1], r[3]))(G4.simular(42)), G4.FIM)
    return [g["meses"][f"2025-{m:02d}"]["receita_bruta"] for m in range(1, 10)]


def construir(versao, saida):
    wb = Workbook()
    wb.properties.creator = "Extensao_Artesa_Digital (dados ficticios)"
    ws0 = wb.active
    ws0.title = "LEIA-ME"
    S = {"LEIA-ME": ws0}
    for nome in ABAS[1:]:
        if versao >= CRIA_NA_VERSAO[nome]:
            S[nome] = wb.create_sheet(nome)
            if nome in CORES:
                S[nome].sheet_properties.tabColor = CORES[nome]
    produtos = ler_csv(DADOS / "Referencia" / "produtos.csv")
    materiais = ler_csv(DADOS / "Referencia" / "materiais.csv")
    ficha = ler_csv(DADOS / "Referencia" / "ficha_tecnica.csv")
    np_, nm_ = len(produtos), len(materiais)          # 14 e 11

    # ------------------------------------------------------------------ LEIA-ME
    ws = S["LEIA-ME"]
    linhas = [
        ("Precificação Artesã (Ateliê Ponto Feito): DADOS FICTÍCIOS", True), ("", False),
        ("Para que serve: calcular o custo e o preço de cada peça, ver quais produtos dão sobra de verdade, acompanhar de onde vêm as vendas e vigiar o limite anual do MEI.", False),
        ("Células AMARELAS: você preenche (ou decide). Células CINZAS: são automáticas, não apague.", False),
        ("Comece pela aba Parametros: ali ficam as suas decisões (valor da hora, margem desejada, taxa, horas por mês...). Mudou um número lá, os preços se recalculam sozinhos.", False),
        ("Resumos: Calculadora, Simulador, Ranking, Origem_Vendas, Limite_MEI_2026 e Indicadores. Lançamentos: Vendas_Hist, Compras_Hist, Vendas_Origem, Tempo_Canais e Feedback.", False),
        ("Todos os dados são fictícios (gerados por programa). Nenhuma pessoa ou negócio real.", False),
        ("O limite do MEI é de R$ 81.000,00 por ano (2025 e 2026). Reajustar preços aumenta o faturamento: acompanhe a aba Limite_MEI_2026.", False),
        ("As abas de resumo estão protegidas SEM senha (Revisão > Desproteger Planilha), para evitar apagar fórmulas sem querer.", False),
        (("Versão final 1.0." if versao >= 11 else f"Versão em construção (passo {versao} de 11): veja Docs/COMO_CONSTRUIR_A_PLANILHA_V.md."), False)]
    for i, (t, neg) in enumerate(linhas, start=1):
        c = ws.cell(i, 1, t)
        c.font = Font(bold=neg, size=14 if neg else 11)
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 130

    # ------------------------------------------------------------------ v1: Parametros e cadastros
    ws = S["Parametros"]
    cab(ws, ["Parâmetro", "Valor", "Unidade", "Observação"])
    rot = {"valor_hora": "Valor da hora de trabalho", "margem_desejada": "Margem desejada", "taxa_transacao": "Taxa de transação digital",
           "horas_produtivas_mes": "Horas produtivas por mês", "embalagem_por_unidade": "Embalagem por unidade",
           "teto_reajuste": "Teto de reajuste por ciclo"}
    for i, (k, v, u, o) in enumerate(V.PARAMETROS, start=2):
        ws.cell(i, 1, rot[k]); ws.cell(i, 2, v); ws.cell(i, 3, u); ws.cell(i, 4, o)
    ws.cell(8, 1, "Limite anual do MEI"); ws.cell(8, 2, V.LIMITE_MEI); ws.cell(8, 3, "R$/ano")
    ws.cell(8, 4, "receita bruta máxima por ano em 2025 e 2026 (Docs/LIMITE_MEI.md do capítulo IV)")
    fm = {2: FMT_MOEDA, 3: FMT_PCT, 4: FMT_PCT, 5: "0", 6: FMT_MOEDA, 7: FMT_PCT, 8: FMT_MOEDA}
    for r, f in fm.items():
        ws.cell(r, 2).number_format = f
    pint(ws, "B", COR_ENTRADA, 2, 8)
    cab(ws, ["Custo fixo", "Valor mensal"], 10)
    ws.row_dimensions[10].height = 20
    for i, (d, v) in enumerate(V.CUSTOS_FIXOS, start=11):
        ws.cell(i, 1, d); ws.cell(i, 2, v).number_format = FMT_MOEDA
    pint(ws, "AB", COR_ENTRADA, 11, 13)
    ws.cell(14, 1, "Total de custos fixos por mês"); ws.cell(14, 2, "=SUM(B11:B13)").number_format = FMT_MOEDA
    ws.cell(15, 1, "Custo fixo por hora de trabalho"); ws.cell(15, 2, "=B14/B5").number_format = '"R$" #,##0.0000'
    pint(ws, "B", COR_AUTO, 14, 15)
    larg(ws, {"A": 34, "B": 14, "C": 14, "D": 90})

    ws = S["Produtos"]
    cab(ws, ["Código", "Produto", "Categoria", "Preço de venda atual", "Tempo de produção (min)"])
    for cod, nome, cat, preco, tempo in produtos:
        ws.append([cod, nome, cat, n(preco), int(tempo)])
    pint(ws, "ABCDE", COR_ENTRADA, 2, np_ + 1, {"D": FMT_MOEDA})
    larg(ws, {"A": 9, "B": 34, "C": 13, "D": 16, "E": 16}); ws.freeze_panes = "A2"

    ws = S["Materiais"]
    cab(ws, ["Código", "Material", "Unidade", "Estoque mínimo", "Fornecedor", "Custo médio no cap. IV"])
    for cod, nome, un, emin, forn, cref in materiais:
        ws.append([cod, nome, un, n(emin), forn, n(cref)])
    pint(ws, "ABCDEF", COR_ENTRADA, 2, nm_ + 1, {"F": '"R$" #,##0.0000'})
    larg(ws, {"A": 9, "B": 30, "C": 10, "D": 11, "E": 20, "F": 14}); ws.freeze_panes = "A2"

    # ------------------------------------------------------------------ v2: compras e custo atual
    if versao >= 2:
        ws = S["Compras_Hist"]
        cab(ws, ["Data", "Código do material", "Qtd", "Valor total", "Fornecedor"])
        for d, m, q, v, f in ler_csv(DADOS / "Historico" / "compras_out2025_a_abr2026.csv"):
            ws.append([dnum(d), m, n(q), n(v), f])
        pint(ws, "ABCDE", COR_ENTRADA, 2, LIN, {"A": FMT_DATA, "D": FMT_MOEDA})
        larg(ws, {"A": 12, "B": 14, "C": 8, "D": 13, "E": 20}); ws.freeze_panes = "A2"
        ws = S["Materiais"]
        for j, t in enumerate(["Custo médio atual", "Variação vs cap. IV", "Situação do preço"], start=7):
            c = ws.cell(1, j, t); c.fill, c.font = COR_CAB, FONTE_CAB
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        for r in range(2, nm_ + 2):
            ws[f"G{r}"] = (f"=IFERROR(SUMIF(Compras_Hist!$B$2:$B${LIN},A{r},Compras_Hist!$D$2:$D${LIN})/"
                           f"SUMIF(Compras_Hist!$B$2:$B${LIN},A{r},Compras_Hist!$C$2:$C${LIN}),F{r})")
            ws[f"H{r}"] = f"=G{r}/F{r}-1"
            ws[f"I{r}"] = f'=IF(H{r}>0.08,"ENCARECENDO","ok")'
        pint(ws, "GHI", COR_AUTO, 2, nm_ + 1, {"G": '"R$" #,##0.0000', "H": FMT_PCT})
        larg(ws, {"G": 14, "H": 13, "I": 16})
        ws.conditional_formatting.add(f"I2:I{nm_ + 1}", FormulaRule(formula=['I2="ENCARECENDO"'], fill=COR_ALERTA))

    # ------------------------------------------------------------------ v3: ficha técnica
    if versao >= 3:
        ws = S["Ficha_Tecnica"]
        cab(ws, ["Cód. produto", "Cód. material", "Qtd por unidade", "Custo da linha"])
        for p, m, q in ficha:
            ws.append([p, m, n(q)])
        nf = len(ficha)
        for r in range(2, nf + 2):
            ws[f"D{r}"] = f"=C{r}*VLOOKUP(B{r},Materiais!$A$2:$G${nm_ + 1},7,FALSE)"
        pint(ws, "ABC", COR_ENTRADA, 2, nf + 1)
        pint(ws, "D", COR_AUTO, 2, nf + 1, {"D": FMT_MOEDA})
        larg(ws, {"A": 12, "B": 13, "C": 14, "D": 14}); ws.freeze_panes = "A2"

    # ------------------------------------------------------------------ v4/v5: Calculadora
    if versao >= 4:
        ws = S["Calculadora"]
        titulos = ["Código", "Produto", "Tempo (min)", "Material", "Mão de obra", "Custos fixos rateados", "Embalagem", "Custo total"]
        if versao >= 5:
            titulos += ["Preço atual", "Margem real atual", "Preço sugerido", "Preço aplicado (com teto)", "Margem nova",
                        "Reajuste", "Situação"]
        cab(ws, titulos)
        nf = len(ficha)
        for i in range(np_):
            r = i + 2
            ws[f"A{r}"] = f"=Produtos!A{r}"
            ws[f"B{r}"] = f"=Produtos!B{r}"
            ws[f"C{r}"] = f"=Produtos!E{r}"
            ws[f"D{r}"] = f"=SUMIF(Ficha_Tecnica!$A$2:$A${nf + 1},A{r},Ficha_Tecnica!$D$2:$D${nf + 1})"
            ws[f"E{r}"] = f"=C{r}/60*{P_HORA}"
            ws[f"F{r}"] = f"=C{r}/60*{P_FIXOH}"
            ws[f"G{r}"] = f"={P_EMB}"
            ws[f"H{r}"] = f"=SUM(D{r}:G{r})"
            if versao >= 5:
                ws[f"I{r}"] = f"=Produtos!D{r}"
                ws[f"J{r}"] = f"=(I{r}*(1-{P_TAXA})-H{r})/I{r}"
                ws[f"K{r}"] = f"=ROUNDUP(H{r}/(1-{P_TAXA}-{P_MARG}),0)-0.1"
                ws[f"L{r}"] = (f"=IF(K{r}<=I{r},I{r},MAX(I{r},MIN(K{r},ROUNDDOWN(I{r}*(1+{P_TETO})+0.1,0)-0.1)))")
                ws[f"M{r}"] = f"=(L{r}*(1-{P_TAXA})-H{r})/L{r}"
                ws[f"N{r}"] = f"=L{r}/I{r}-1"
                ws[f"O{r}"] = f'=IF(J{r}>={P_MARG},"OK","REAJUSTAR")'
        ult = np_ + 1
        ncol = "O" if versao >= 5 else "H"
        pint(ws, "".join(chr(c) for c in range(ord("A"), ord(ncol) + 1)), COR_AUTO, 2, ult,
             {"D": FMT_MOEDA, "E": FMT_MOEDA, "F": FMT_MOEDA, "G": FMT_MOEDA, "H": FMT_MOEDA, "I": FMT_MOEDA,
              "J": FMT_PCT, "K": FMT_MOEDA, "L": FMT_MOEDA, "M": FMT_PCT, "N": FMT_PCT})
        larg(ws, {"A": 9, "B": 32, "C": 10, "D": 11, "E": 12, "F": 13, "G": 11, "H": 12, "I": 12, "J": 13, "K": 13,
                  "L": 15, "M": 12, "N": 10, "O": 13})
        ws.freeze_panes = "C2"
        if versao >= 5:
            ws.conditional_formatting.add(f"O2:O{ult}", FormulaRule(formula=['O2="REAJUSTAR"'], fill=COR_ALERTA))
            ws.conditional_formatting.add(f"O2:O{ult}", FormulaRule(formula=['O2="OK"'], fill=COR_OK))
            ws.conditional_formatting.add(f"J2:J{ult}", FormulaRule(formula=["J2<0"], fill=COR_ALERTA))

    # ------------------------------------------------------------------ v6: Simulador
    if versao >= 6:
        ws = S["Simulador"]
        ws["A1"] = "Simulador de peça"; ws["A1"].font = Font(bold=True, size=14)
        ws["A2"] = "Escolha a peça:"; ws["B2"] = produtos[0][1]
        ws["A3"] = "Quantidade:"; ws["B3"] = 1
        pint(ws, "B", COR_ENTRADA, 2, 3)
        m = f"MATCH($B$2,Calculadora!$B$2:$B${np_ + 1},0)"
        itens = [("Material (por peça)", "D", FMT_MOEDA), ("Mão de obra (por peça)", "E", FMT_MOEDA),
                 ("Custos fixos rateados (por peça)", "F", FMT_MOEDA), ("Embalagem (por peça)", "G", FMT_MOEDA),
                 ("Custo total (por peça)", "H", FMT_MOEDA), ("Preço atual", "I", FMT_MOEDA),
                 ("Preço sugerido", "K", FMT_MOEDA), ("Preço aplicado", "L", FMT_MOEDA), ("Margem real no preço aplicado", "M", FMT_PCT)]
        for i, (rotulo, col, f) in enumerate(itens, start=5):
            ws[f"A{i}"] = rotulo
            ws[f"B{i}"] = f"=INDEX(Calculadora!${col}$2:${col}${np_ + 1},{m})"
            ws[f"B{i}"].number_format = f
        ws["A15"] = "Total da venda (preço aplicado x quantidade)"; ws["B15"] = "=B12*B3"
        ws["A16"] = "Sobra total depois de pagar tudo, inclusive o seu trabalho"
        ws["B16"] = f"=B15*(1-{P_TAXA})-B9*B3"
        ws["A17"] = "Horas de trabalho nessa venda"
        ws["B17"] = f"=INDEX(Calculadora!$C$2:$C${np_ + 1},{m})/60*B3"
        ws["B15"].number_format = ws["B16"].number_format = FMT_MOEDA
        ws["B17"].number_format = "0.0"
        pint(ws, "B", COR_AUTO, 5, 17)
        larg(ws, {"A": 56, "B": 28})
        dv = DataValidation(type="list", formula1=f"=Produtos!$B$2:$B${np_ + 1}", allow_blank=False)
        dv.error, dv.errorTitle = "Escolha uma peça da lista.", "Peça inválida"
        ws.add_data_validation(dv); dv.add("B2")

    # ------------------------------------------------------------------ v7: histórico de vendas e Ranking
    if versao >= 7:
        ws = S["Vendas_Hist"]
        cab(ws, ["Pedido", "Data", "Código do produto", "Qtd", "Preço unitário", "Forma de pagamento", "Valor", "1ª linha do pedido"])
        dados = ler_csv(DADOS / "Historico" / "vendas_out2025_a_abr2026.csv")
        for i, (ped, d, cod, q, pu, forma) in enumerate(dados, start=2):
            ws.append([int(ped), dnum(d), cod, int(q), n(pu), forma])
        for r in range(2, LIN + 1):
            ws[f"G{r}"] = f'=IF(D{r}="","",D{r}*E{r})'
            ws[f"H{r}"] = f'=IF(A{r}="","",IF(COUNTIF($A$2:A{r},A{r})=1,1,0))'
        pint(ws, "ABCDEF", COR_ENTRADA, 2, LIN, {"B": FMT_DATA, "E": FMT_MOEDA})
        pint(ws, "GH", COR_AUTO, 2, LIN, {"G": FMT_MOEDA})
        larg(ws, {"A": 9, "B": 12, "C": 13, "D": 6, "E": 13, "F": 14, "G": 12, "H": 12}); ws.freeze_panes = "A2"
        ws = S["Ranking"]
        cab(ws, ["Código", "Produto", "Unidades vendidas", "Receita", "Sobra estimada", "Posição (unidades)"])
        for i in range(np_):
            r = i + 2
            ws[f"A{r}"] = f"=Produtos!A{r}"
            ws[f"B{r}"] = f"=Produtos!B{r}"
            ws[f"C{r}"] = f"=SUMIF(Vendas_Hist!$C$2:$C${LIN},A{r},Vendas_Hist!$D$2:$D${LIN})"
            ws[f"D{r}"] = f"=SUMIF(Vendas_Hist!$C$2:$C${LIN},A{r},Vendas_Hist!$G$2:$G${LIN})"
            if versao >= 5:
                ws[f"E{r}"] = f"=C{r}*(Calculadora!I{r}*(1-{P_TAXA})-Calculadora!H{r})"
            ws[f"F{r}"] = f"=RANK(C{r},$C$2:$C${np_ + 1})"
        pint(ws, "ABCDEF", COR_AUTO, 2, np_ + 1, {"D": FMT_MOEDA, "E": FMT_MOEDA})
        larg(ws, {"A": 9, "B": 32, "C": 12, "D": 14, "E": 14, "F": 12}); ws.freeze_panes = "A2"
        ws.conditional_formatting.add(f"E2:E{np_ + 1}", FormulaRule(formula=["E2<0"], fill=COR_ALERTA))

    # ------------------------------------------------------------------ v8: vendas com origem e tempo por canal
    if versao >= 8:
        ws = S["Vendas_Origem"]
        cab(ws, ["Pedido", "Data", "Código do produto", "Qtd", "Preço unitário", "Origem da venda", "Forma de pagamento", "Valor", "1ª linha do pedido"])
        for ped, d, cod, q, pu, origem, forma in ler_csv(DADOS / "Monitoramento" / "vendas_15_dias.csv"):
            ws.append([int(ped), dnum(d), cod, int(q), n(pu), origem, forma])
        for r in range(2, LIN + 1):
            ws[f"H{r}"] = f'=IF(D{r}="","",D{r}*E{r})'
            ws[f"I{r}"] = f'=IF(A{r}="","",IF(COUNTIF($A$2:A{r},A{r})=1,1,0))'
        pint(ws, "ABCDEFG", COR_ENTRADA, 2, LIN, {"B": FMT_DATA, "E": FMT_MOEDA})
        pint(ws, "HI", COR_AUTO, 2, LIN, {"H": FMT_MOEDA})
        larg(ws, {"A": 9, "B": 12, "C": 13, "D": 6, "E": 13, "F": 22, "G": 14, "H": 12, "I": 12}); ws.freeze_panes = "A2"
        ws = S["Tempo_Canais"]
        cab(ws, ["Data", "Canal", "Minutos investidos"])
        for d, canal, mi in ler_csv(DADOS / "Monitoramento" / "tempo_por_canal.csv"):
            ws.append([dnum(d), canal, int(mi)])
        pint(ws, "ABC", COR_ENTRADA, 2, LIN, {"A": FMT_DATA})
        larg(ws, {"A": 12, "B": 22, "C": 12}); ws.freeze_panes = "A2"

    # ------------------------------------------------------------------ v9: Origem_Vendas
    if versao >= 9:
        ws = S["Origem_Vendas"]
        cab(ws, ["Canal", "Pedidos", "Unidades", "Receita", "% da receita", "Ticket médio", "Minutos investidos", "Receita por hora"])
        for i, canal in enumerate(V.CANAIS, start=2):
            ws[f"A{i}"] = canal
            ws[f"B{i}"] = f"=SUMIFS(Vendas_Origem!$I$2:$I${LIN},Vendas_Origem!$F$2:$F${LIN},A{i})"
            ws[f"C{i}"] = f"=SUMIFS(Vendas_Origem!$D$2:$D${LIN},Vendas_Origem!$F$2:$F${LIN},A{i})"
            ws[f"D{i}"] = f"=SUMIFS(Vendas_Origem!$H$2:$H${LIN},Vendas_Origem!$F$2:$F${LIN},A{i})"
            ws[f"E{i}"] = f"=IFERROR(D{i}/$D$7,0)"
            ws[f"F{i}"] = f"=IFERROR(D{i}/B{i},0)"
            ws[f"G{i}"] = f"=SUMIFS(Tempo_Canais!$C$2:$C${LIN},Tempo_Canais!$B$2:$B${LIN},A{i})"
            ws[f"H{i}"] = f'=IF(G{i}=0,"sem tempo registrado",D{i}/(G{i}/60))'
        ws["A7"] = "Total"
        for col in "BCDG":
            ws[f"{col}7"] = f"=SUM({col}2:{col}6)"
        ws["E7"] = "=SUM(E2:E6)"
        ws["F7"] = "=IFERROR(D7/B7,0)"
        pint(ws, "ABCDEFGH", COR_AUTO, 2, 7, {"D": FMT_MOEDA, "E": FMT_PCT, "F": FMT_MOEDA, "H": FMT_MOEDA})
        for col in "ABCDEFGH":
            ws[f"{col}7"].font = Font(bold=True)
        ws["A9"] = "Antes x depois (15 dias cada)"; ws["A9"].font = Font(bold=True, size=12)
        cab(ws, ["Período", "Início", "Fim", "Pedidos", "Unidades", "Receita"], 10)
        ws["A11"] = "Antes (preços antigos, sem origem)"; ws["B11"] = V.ANTES_INI; ws["C11"] = V.FIM_HIST
        ws["A12"] = "Depois (preços novos, com origem)"; ws["B12"] = V.MON_INI; ws["C12"] = V.MON_FIM
        for r, (aba, ped, uni, val, dat) in {11: ("Vendas_Hist", "H", "D", "G", "B"), 12: ("Vendas_Origem", "I", "D", "H", "B")}.items():
            crit = f'{aba}!${dat}$2:${dat}${LIN},">="&$B{r},{aba}!${dat}$2:${dat}${LIN},"<="&$C{r}'
            ws[f"D{r}"] = f"=SUMIFS({aba}!${ped}$2:${ped}${LIN},{crit})"
            ws[f"E{r}"] = f"=SUMIFS({aba}!${uni}$2:${uni}${LIN},{crit})"
            ws[f"F{r}"] = f"=SUMIFS({aba}!${val}$2:${val}${LIN},{crit})"
        ws["A13"] = "Variação da receita"; ws["F13"] = "=F12/F11-1"
        pint(ws, "BC", COR_ENTRADA, 11, 12, {"B": FMT_DATA, "C": FMT_DATA})
        pint(ws, "DEF", COR_AUTO, 11, 13, {"F": FMT_MOEDA})
        ws["F13"].number_format = FMT_PCT
        ws["A14"] = ("Atenção: 15 dias e uma pessoa são uma amostra pequena. A variação mistura reajuste de preços, época do mês e "
                     "sorte; não prova que os canais digitais causaram o aumento.")
        ws["A14"].alignment = Alignment(wrap_text=True, vertical="top"); ws.merge_cells("A14:H14"); ws.row_dimensions[14].height = 34
        larg(ws, {"A": 34, "B": 12, "C": 12, "D": 14, "E": 12, "F": 14, "G": 18, "H": 22})
        ch = BarChart(); ch.type = "col"; ch.title = "Receita por origem da venda (10/04 a 24/04/2026)"
        ch.y_axis.title = "R$"; ch.legend = None; ch.height, ch.width = 8, 16
        ch.add_data(Reference(ws, min_col=4, min_row=1, max_row=6), titles_from_data=True)
        ch.set_categories(Reference(ws, min_col=1, min_row=2, max_row=6))
        ws.add_chart(ch, "A17")

    # ------------------------------------------------------------------ v10: Limite_MEI_2026
    if versao >= 10:
        ws = S["Limite_MEI_2026"]
        cab(ws, ["Mês", "Receita bruta", "Acumulado no ano", "% do limite anual", "Confere com a média mensal?"])
        iv = receita_mensal_iv()
        meses = [date(2025, m, 1) for m in range(1, 13)] + [date(2026, m, 1) for m in range(1, 5)]
        for i, d in enumerate(meses, start=2):
            ws[f"A{i}"] = d
            if d < date(2025, 10, 1):
                ws[f"B{i}"] = iv[d.month - 1]            # entrada: vem do capítulo IV (jan a set/2025)
            else:
                crit = lambda aba, col: (f'SUMIFS({aba}!${col}$2:${col}${LIN},{aba}!$B$2:$B${LIN},">="&A{i},'
                                         f'{aba}!$B$2:$B${LIN},"<="&EOMONTH(A{i},0))')
                ws[f"B{i}"] = f"={crit('Vendas_Hist', 'G')}" + (f"+{crit('Vendas_Origem', 'H')}" if versao >= 8 else "")
            ws[f"C{i}"] = f"=B{i}" if d.month == 1 else f"=C{i - 1}+B{i}"
            ws[f"D{i}"] = f"=C{i}/{P_LIM}"
            ws[f"E{i}"] = f'=IF(B{i}>{P_LIM}/12,"acima de R$ 6.750,00","ok")'
        ult = len(meses) + 1
        pint(ws, "A", COR_AUTO, 2, ult, {"A": FMT_MES})
        pint(ws, "B", COR_ENTRADA, 2, 10, {"B": FMT_MOEDA})
        pint(ws, "B", COR_AUTO, 11, ult, {"B": FMT_MOEDA})
        pint(ws, "CDE", COR_AUTO, 2, ult, {"C": FMT_MOEDA, "D": "0.00%"})
        ws.conditional_formatting.add(f"D2:D{ult}", FormulaRule(formula=["D2>=0.7"], fill=COR_ALERTA))
        r0 = ult + 2
        lin = [("Total de 2025", f'=SUMIFS(B2:B{ult},A2:A{ult},"<="&DATE(2025,12,31))', FMT_MOEDA),
               ("% do limite em 2025", f"=B{r0}/{P_LIM}", "0.00%"),
               ("Acumulado de 2026 até 24/04", f'=SUMIFS(B2:B{ult},A2:A{ult},">="&DATE(2026,1,1))', FMT_MOEDA),
               ("% do limite em 2026 até 24/04", f"=B{r0 + 2}/{P_LIM}", "0.00%"),
               ("Dias decorridos de 2026 (até 24/04)", "=DATE(2026,4,24)-DATE(2026,1,1)+1", "0"),
               ("Projeção de 2026 no ritmo do ano", f"=B{r0 + 2}/B{r0 + 4}*365", FMT_MOEDA),
               ("% do limite (projeção do ano)", f"=B{r0 + 5}/{P_LIM}", "0.0%"),
               ("Projeção de 2026 no ritmo dos 15 dias (teste de estresse)", "=Origem_Vendas!D7/15*365" if versao >= 9 else 0, FMT_MOEDA),
               ("% do limite (teste de estresse)", f"=B{r0 + 7}/{P_LIM}", "0.0%"),
               ("Situação", f'=IF(MAX(B{r0 + 5},B{r0 + 7})>0.9*{P_LIM},"ATENÇÃO: perto do limite",'
                            f'IF(MAX(B{r0 + 5},B{r0 + 7})>0.7*{P_LIM},"Acompanhar de perto","Dentro da folga"))', None)]
        for i, (rot_, f, fmt) in enumerate(lin):
            ws[f"A{r0 + i}"] = rot_; ws[f"B{r0 + i}"] = f
            if fmt:
                ws[f"B{r0 + i}"].number_format = fmt
            ws[f"A{r0 + i}"].font = Font(bold=True)
        pint(ws, "B", COR_AUTO, r0, r0 + len(lin) - 1)
        for i, (_, _, fmt) in enumerate(lin):
            if fmt:
                ws[f"B{r0 + i}"].number_format = fmt
        ws[f"A{r0 + len(lin) + 1}"] = ("Reajustar preços aumenta a receita bruta. O limite do MEI conta a receita bruta do ano-calendário "
                                       "(R$ 81.000,00 em 2025 e 2026). Não substitui orientação contábil.")
        ws.merge_cells(f"A{r0 + len(lin) + 1}:E{r0 + len(lin) + 1}")
        ws[f"A{r0 + len(lin) + 1}"].alignment = Alignment(wrap_text=True); ws.row_dimensions[r0 + len(lin) + 1].height = 34
        larg(ws, {"A": 52, "B": 18, "C": 18, "D": 16, "E": 26}); ws.freeze_panes = "A2"
        ws.conditional_formatting.add(f"E2:E{ult}", FormulaRule(formula=['E2<>"ok"'], fill=COR_ALERTA))

    # ------------------------------------------------------------------ v11: Feedback, Indicadores, listas e proteção
    if versao >= 11:
        ws = S["Feedback"]
        cab(ws, ["Pergunta (nota de 1 a 5)", "Antes", "Depois", "Variação"])
        for i, (p, a, b) in enumerate(V.FEEDBACK, start=2):
            ws.append([p, a, b]); ws[f"D{i}"] = f"=C{i}-B{i}"
        ws["A7"] = "Média"; ws["B7"] = "=AVERAGE(B2:B6)"; ws["C7"] = "=AVERAGE(C2:C6)"; ws["D7"] = "=C7-B7"
        ws["A8"] = "Valores de demonstração (fictícios). Na ação real, as notas vêm do formulário aplicado antes e depois."
        pint(ws, "ABC", COR_ENTRADA, 2, 6); pint(ws, "D", COR_AUTO, 2, 7); pint(ws, "BC", COR_AUTO, 7, 7)
        for col in "BCD":
            ws[f"{col}7"].number_format = "0.00"
        dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
        dv.error, dv.errorTitle = "Use uma nota de 1 a 5.", "Nota inválida"
        ws.add_data_validation(dv); dv.add("B2:C6")
        larg(ws, {"A": 74, "B": 10, "C": 10, "D": 10})
        ws = S["Indicadores"]
        cab(ws, ["Indicador", "Meta", "Resultado (demonstração)", "Meta atingida?"])
        ult = np_ + 1
        ind = [
            ("Produtos com custo calculado (de 14)", 14, f"=COUNT(Calculadora!H2:H{ult})", "=IF(C{r}>=B{r},\"SIM\",\"NÃO\")", "0"),
            ("Produtos com margem real dentro da meta ANTES do reajuste (de 14)", "", f'=COUNTIF(Calculadora!O2:O{ult},"OK")', '="informativo"', "0"),
            ("Produtos com margem dentro da meta DEPOIS do 1º ciclo de reajuste (meta: 12 de 14 ao fim de 3 ciclos)", 12, f'=COUNTIF(Calculadora!M2:M{ult},">="&{P_MARG})', "=IF(C{r}>=B{r},\"SIM\",\"NÃO\")", "0"),
            ("Vendas do monitoramento com a origem registrada", 0.9, f'=COUNTA(Vendas_Origem!F2:F{LIN})/COUNTA(Vendas_Origem!A2:A{LIN})', "=IF(C{r}>=B{r},\"SIM\",\"NÃO\")", "0%"),
            ("Parte da receita vinda dos canais digitais (WhatsApp + Instagram)", 0.3, "=Origem_Vendas!E2+Origem_Vendas!E3", "=IF(C{r}>=B{r},\"SIM\",\"NÃO\")", "0.0%"),
            ("Variação da receita: 15 dias depois x 15 dias antes", 0.1, "=Origem_Vendas!F13", "=IF(C{r}>=B{r},\"SIM\",\"NÃO\")", "0.0%"),
            ("Satisfação média depois da ação (nota de 1 a 5)", 4, "=Feedback!C7", "=IF(C{r}>=B{r},\"SIM\",\"NÃO\")", "0.00"),
            ("Projeção de 2026 no ritmo do ano, como parte do limite do MEI (máximo)", 0.7, f"=Limite_MEI_2026!B{len(meses) + 9}", "=IF(C{r}<=B{r},\"SIM\",\"NÃO\")", "0.0%"),
        ]
        for i, (rot_, meta, f, ok, fmt) in enumerate(ind, start=2):
            ws[f"A{i}"] = rot_; ws[f"B{i}"] = meta; ws[f"C{i}"] = f; ws[f"D{i}"] = ok.format(r=i)
            ws[f"B{i}"].number_format = ws[f"C{i}"].number_format = fmt
        pint(ws, "B", COR_ENTRADA, 2, len(ind) + 1, None)
        pint(ws, "CD", COR_AUTO, 2, len(ind) + 1, None)
        ws.conditional_formatting.add(f"D2:D{len(ind) + 1}", FormulaRule(formula=['D2="SIM"'], fill=COR_OK))
        ws.conditional_formatting.add(f"D2:D{len(ind) + 1}", FormulaRule(formula=['D2="NÃO"'], fill=COR_ALERTA))
        ws[f"A{len(ind) + 3}"] = "Indicadores qualitativos (autonomia no uso da planilha, uso do catálogo) entram no diário de campo (Docs/), não aqui."
        larg(ws, {"A": 78, "B": 10, "C": 24, "D": 16})
        # lista suspensa da origem e dos canais
        dv = DataValidation(type="list", formula1='"' + ",".join(V.CANAIS) + '"', allow_blank=True)
        dv.error, dv.errorTitle = "Escolha um canal da lista.", "Origem inválida"
        S["Vendas_Origem"].add_data_validation(dv); dv.add(f"F2:F{LIN}")
        dv2 = DataValidation(type="list", formula1='"' + ",".join(V.CANAIS) + '"', allow_blank=True)
        S["Tempo_Canais"].add_data_validation(dv2); dv2.add(f"B2:B{LIN}")
        dv3 = DataValidation(type="list", formula1='"pix,dinheiro,cartao,fiado"', allow_blank=True)
        S["Vendas_Hist"].add_data_validation(dv3); dv3.add(f"F2:F{LIN}")
        dv4 = DataValidation(type="list", formula1='"pix,dinheiro,cartao,fiado"', allow_blank=True)
        S["Vendas_Origem"].add_data_validation(dv4); dv4.add(f"G2:G{LIN}")
        # proteção sem senha nas abas de resumo
        for nome in ("Calculadora", "Ranking", "Origem_Vendas", "Limite_MEI_2026", "Indicadores"):
            w = S[nome]
            w.protection.sheet = True
            w.protection.formatCells = False
            w.protection.formatColumns = False
            w.protection.formatRows = False
        for c in ("B11", "B12", "C11", "C12"):          # datas do antes x depois podem ser mudadas
            S["Origem_Vendas"][c].protection = Protection(locked=False)
    # impressão: abas de resumo em paisagem, cabendo na largura da página
    from openpyxl.worksheet.properties import PageSetupProperties
    for nome in ("Parametros", "Materiais", "Calculadora", "Simulador", "Ranking", "Origem_Vendas", "Limite_MEI_2026",
                 "Indicadores", "Feedback"):
        if nome in S:
            w = S[nome]
            w.page_setup.orientation = "landscape"
            w.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
            w.page_setup.fitToWidth, w.page_setup.fitToHeight = 1, 0
    wb.save(saida)
    return saida


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--versao", type=int, default=11)
    ap.add_argument("--saida", default=None)
    ap.add_argument("--todas", action="store_true")
    ap.add_argument("--saida-pasta", default=None)
    a = ap.parse_args()
    if a.todas:
        pasta = Path(a.saida_pasta or RAIZ / "_versoes")
        pasta.mkdir(parents=True, exist_ok=True)
        nomes = {1: "parametros_e_cadastros", 2: "compras_e_custo_atual", 3: "ficha_tecnica", 4: "custos_na_calculadora",
                 5: "preco_sugerido_e_aplicado", 6: "simulador", 7: "historico_e_ranking", 8: "vendas_com_origem",
                 9: "origem_vendas", 10: "limite_mei_2026", 11: "completa"}
        for v in range(1, 12):
            print(construir(v, pasta / f"v{v:02d}_{nomes[v]}.xlsx"))
    else:
        saida = Path(a.saida or RAIZ / "02-Precificacao" / "Precificacao_Artesa.xlsx")
        saida.parent.mkdir(parents=True, exist_ok=True)
        print(construir(a.versao, saida))


if __name__ == "__main__":
    main()
