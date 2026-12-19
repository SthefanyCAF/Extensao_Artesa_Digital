"""Gera os dados FICTÍCIOS do Projeto de Extensão IV (artesã MEI) e o gabarito de conferência.

Tudo aqui é inventado por um programa: a artesã, os clientes, os preços e os valores.
O gerador tem uma TRAVA DE SEGURANÇA: ele recusa gerar uma base cujo faturamento do ano
ultrapasse o limite anual do MEI (R$ 81.000,00 em 2025) ou que tenha um mês acima da média
mensal de referência (R$ 6.750,00). Assim, os dados nunca "estouram" o teto do MEI.

Uso (na raiz do projeto):
    python Src/gerar_dados_brutos.py
    python Src/gerar_dados_brutos.py --semente 42

Só usa a biblioteca padrão do Python (3.9+). Mesma semente = mesmos arquivos.
"""
import argparse
import csv
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ parâmetros do MEI e do período
LIMITE_MEI_ANUAL = 81000.00          # teto de receita bruta anual do MEI em 2025 (e em 2026)
MEDIA_MENSAL_REF = LIMITE_MEI_ANUAL / 12   # R$ 6.750,00
DAS_MEI_2025 = 76.90                 # comércio/indústria: 5% de R$ 1.518,00 (R$ 75,90) + R$ 1,00 de ICMS
INICIO = date(2025, 1, 1)
FIM_CADERNO = date(2025, 8, 31)      # o caderno vai até o fim de agosto (migração)
FIM = date(2025, 9, 30)              # setembro = acompanhamento (já digitado na planilha)

# ------------------------------------------------------------------ catálogo fictício
# (código, nome, categoria, preço de venda, minutos de produção)
PRODUTOS = [
    ("P01", "Bolsa de crochê pequena", "Bolsas", 89.90, 240),
    ("P02", "Bolsa de crochê grande", "Bolsas", 139.90, 420),
    ("P03", "Sousplat de crochê (unidade)", "Casa", 24.90, 45),
    ("P04", "Jogo de porta-copos (4 un.)", "Casa", 34.90, 60),
    ("P05", "Amigurumi urso", "Amigurumi", 59.90, 180),
    ("P06", "Amigurumi coelho", "Amigurumi", 54.90, 160),
    ("P07", "Chaveiro de crochê", "Acessórios", 14.90, 25),
    ("P08", "Painel de macramê pequeno", "Decoração", 79.90, 150),
    ("P09", "Porta-vaso de macramê", "Decoração", 44.90, 90),
    ("P10", "Tapete de barbante redondo", "Casa", 119.90, 300),
    ("P11", "Cesto organizador de barbante", "Casa", 64.90, 120),
    ("P12", "Kit lembrancinha (10 chaveiros)", "Kits", 119.00, 240),
    ("P13", "Gorro de crochê", "Acessórios", 49.90, 120),
    ("P14", "Manta de bebê", "Bebê", 189.90, 600),
]
# (código, nome, unidade, preço-base, lote de compra, estoque mínimo, fornecedor fictício)
MATERIAIS = [
    ("M01", "Barbante cru 500 g", "rolo", 26.50, 6, 2.0, "Armarinho Central"),
    ("M02", "Fio de algodão 200 g", "novelo", 13.80, 10, 3.0, "Armarinho Central"),
    ("M03", "Linha para amigurumi 100 g", "novelo", 8.70, 10, 3.0, "Casa dos Fios"),
    ("M04", "Enchimento de fibra", "kg", 21.00, 2, 0.4, "Casa dos Fios"),
    ("M05", "Olhos de segurança", "par", 0.85, 20, 5.0, "Casa dos Fios"),
    ("M06", "Argola de madeira", "unidade", 3.00, 10, 3.0, "Madeiras & Cia"),
    ("M07", "Alça de bolsa", "par", 11.50, 4, 1.0, "Armarinho Central"),
    ("M08", "Forro de tecido", "metro", 17.00, 3, 0.6, "Tecidos do Bairro"),
    ("M09", "Zíper", "unidade", 4.20, 10, 3.0, "Armarinho Central"),
    ("M10", "Argola de chaveiro", "unidade", 0.75, 50, 10.0, "Casa dos Fios"),
    ("M11", "Lã acrílica baby 100 g", "novelo", 10.40, 10, 3.0, "Casa dos Fios"),
]
# (código do produto, código do material, quantidade por unidade)
FICHA_TECNICA = [
    ("P01", "M02", 3), ("P01", "M07", 1), ("P01", "M08", 0.3), ("P01", "M09", 1),
    ("P02", "M02", 5), ("P02", "M07", 1), ("P02", "M08", 0.5), ("P02", "M09", 1),
    ("P03", "M01", 0.3),
    ("P04", "M02", 0.5),
    ("P05", "M03", 2), ("P05", "M04", 0.08), ("P05", "M05", 1),
    ("P06", "M03", 2), ("P06", "M04", 0.07), ("P06", "M05", 1),
    ("P07", "M03", 0.3), ("P07", "M10", 1), ("P07", "M04", 0.01),
    ("P08", "M01", 1), ("P08", "M06", 1),
    ("P09", "M01", 0.5), ("P09", "M06", 1),
    ("P10", "M01", 2.5),
    ("P11", "M01", 1.5),
    ("P12", "M03", 3), ("P12", "M10", 10), ("P12", "M04", 0.1),
    ("P13", "M11", 1.5),
    ("P14", "M11", 5),
]

# Como a artesã costuma ESCREVER no caderno (variantes) -> código. Todas em minúsculas e únicas.
VARIANTES_PRODUTOS = {
    "P01": ["bolsa croche peq", "bolsa de crochê pequena", "bolsinha crochê", "bolsa pequena"],
    "P02": ["bolsa croche grande", "bolsa de crochê grande", "bolsa grande"],
    "P03": ["sousplat", "sousplat de crochê", "sousplat croche"],
    "P04": ["porta copos", "jogo de porta-copos", "porta-copos (jogo)", "jogo porta copo"],
    "P05": ["amigurumi urso", "urso amigurumi", "ursinho"],
    "P06": ["amigurumi coelho", "coelho amigurumi", "coelhinho"],
    "P07": ["chaveiro", "chaveiro croche", "chaveiro de crochê"],
    "P08": ["painel macramê", "painel de macramê", "macramê painel"],
    "P09": ["porta vaso macramê", "porta-vaso macramê", "porta vaso"],
    "P10": ["tapete barbante", "tapete redondo", "tapete de barbante redondo"],
    "P11": ["cesto barbante", "cesto organizador", "cesto organizador de barbante"],
    "P12": ["kit lembrancinha", "kit 10 chaveiros", "lembrancinha kit"],
    "P13": ["gorro", "gorro de crochê", "gorrinho"],
    "P14": ["manta bebê", "manta de bebê", "manta bebe"],
}
# Erros de digitação (NÃO estão na tabela de-para de propósito): código correto
ERROS_DE_DIGITACAO = [("bolça pequena", "P01"), ("amigurumi ursso", "P05"),
                      ("porta-copo jogo", "P04"), ("tapete barbant", "P10")]
VARIANTES_MATERIAIS = {
    "M01": ["barbante", "barbante cru", "barbante 500g"],
    "M02": ["fio algodão", "fio de algodão 200g", "algodão 200g"],
    "M03": ["linha amigurumi", "linha para amigurumi", "linha 100g amigurumi"],
    "M04": ["enchimento", "enchimento de fibra", "fibra"],
    "M05": ["olhos", "olhos de segurança", "olho segurança"],
    "M06": ["argola madeira", "argola de madeira", "argolas de madeira"],
    "M07": ["alça", "alça de bolsa", "alças"],
    "M08": ["forro", "forro de tecido", "tecido forro"],
    "M09": ["zíper", "ziper", "zíper 20cm"],
    "M10": ["argola chaveiro", "argola de chaveiro", "argolinha chaveiro"],
    "M11": ["lã baby", "lã acrílica baby", "lã acrílica"],
}
VARIANTES_DESPESAS = {
    "Feira": ["taxa feira", "feira - taxa", "inscrição feira"],
    "Internet e celular": ["internet", "internet + celular", "celular/internet"],
    "Entrega": ["entrega", "entrega cliente", "frete entrega"],
    "Embalagem": ["embalagem", "sacolinhas e etiquetas", "caixinhas"],
    "Divulgação": ["impulsionar insta", "anúncio instagram", "divulgação"],
    "DAS MEI": ["das", "das mei", "imposto mei"],
    "Taxa de maquininha": ["taxa cartão", "maquininha", "taxa da maquininha"],
}
VARIANTES_PAGAMENTO = {
    "pix": ["pix"],
    "dinheiro": ["dinheiro", "din", "dinheiro vivo"],
    "cartao": ["cartao", "cartão", "cartão déb", "cartão créd"],
    "fiado": ["fiado", "fiad"],
}
NOMES = ["Ana", "Beatriz", "Camila", "Daniela", "Eduarda", "Fernanda", "Gabriela", "Helena", "Isabela",
         "Juliana", "Karina", "Larissa", "Marina", "Natália", "Olívia", "Patrícia", "Renata", "Sabrina",
         "Tatiana", "Vanessa", "Aline", "Bruna", "Carla", "Débora", "Elaine", "Flávia", "Giovana", "Heloísa",
         "Joana", "Kelly", "Luana", "Michele", "Paula", "Raquel", "Simone", "Talita", "Carlos", "Diego",
         "Eduardo", "Felipe", "Gustavo", "Henrique", "João", "Lucas", "Marcos", "Rafael"]

PRECO = {p[0]: p[3] for p in PRODUTOS}
NOME_PROD = {p[0]: p[1] for p in PRODUTOS}
CAT_PROD = {p[0]: p[2] for p in PRODUTOS}
MAT = {m[0]: m for m in MATERIAIS}
BOM = {}
for _p, _m, _q in FICHA_TECNICA:
    BOM.setdefault(_p, []).append((_m, _q))


# ------------------------------------------------------------------ sorteios auxiliares
def poisson(rng, lam):
    limite, k, p = math.exp(-lam), 0, 1.0
    while True:
        k += 1
        p *= rng.random()
        if p <= limite:
            return k - 1


def mult_mes(m):
    return {1: 0.7, 2: 0.8, 3: 0.9, 4: 1.1, 5: 1.6, 6: 1.1, 7: 0.9, 8: 1.0, 9: 0.9, 10: 1.2, 11: 1.2, 12: 1.5}[m]


def mult_dia(d):
    return {0: 0.8, 1: 0.8, 2: 0.9, 3: 0.9, 4: 1.1, 5: 1.3, 6: 0.7}[d.weekday()]


def dia_de_feira(d):
    return d.weekday() == 5 and ((d.day - 1) // 7) in (0, 2)


def peso_produto(cod, mes):
    """Quem tem renda apertada compra mais o que é barato; e há épocas melhores para cada produto."""
    base = (60.0 / PRECO[cod]) ** 0.6
    if cod in ("P13", "P14"):
        base *= {5: 3, 6: 3, 7: 3, 8: 2.5, 4: 1.5, 9: 1.5}.get(mes, 0.3)
    elif CAT_PROD[cod] == "Amigurumi":
        base *= {10: 2.2, 12: 1.6}.get(mes, 1.0)
    elif CAT_PROD[cod] == "Kits":
        base *= {3: 1.8, 4: 1.8, 6: 1.5, 12: 1.4}.get(mes, 1.0)
    elif CAT_PROD[cod] == "Bolsas":
        base *= {5: 1.8, 12: 1.5}.get(mes, 1.0)
    return base


def sem_repeticao(rng, itens, pesos, k):
    itens, pesos, out = list(itens), list(pesos), []
    for _ in range(min(k, len(itens))):
        i = rng.choices(range(len(itens)), weights=pesos)[0]
        out.append(itens.pop(i))
        pesos.pop(i)
    return out


def ultimo_dia(ano, mes):
    prox = date(ano + (mes == 12), mes % 12 + 1, 1)
    return prox - timedelta(days=1)


# ------------------------------------------------------------------ simulação
def simular(semente):
    rng = random.Random(semente)
    estoque = {m[0]: 0.0 for m in MATERIAIS}
    compras, vendas, despesas = [], [], []   # vendas = LINHAS (um produto por linha)
    cartao_mes, linhas_mes, n_pedido = {}, {}, 0

    def comprar(cod, d):
        meses = (d.year - INICIO.year) * 12 + d.month - INICIO.month
        preco = MAT[cod][3] * (1 + 0.005 * meses) * rng.uniform(0.96, 1.04)
        qtd = MAT[cod][4]
        compras.append({"data": d, "material": cod, "qtd": qtd,
                        "valor": round(qtd * round(preco, 2), 2), "fornecedor": MAT[cod][6]})
        estoque[cod] = round(estoque[cod] + qtd, 6)

    for m in MATERIAIS:                       # estoque inicial: 1 lote de cada material
        comprar(m[0], INICIO + timedelta(days=1))

    d = INICIO
    while d <= FIM:
        mm = mult_mes(d.month)
        n_online = poisson(rng, 0.75 * mm * mult_dia(d))
        n_feira = poisson(rng, 3.5 * mm ** 0.5) if dia_de_feira(d) else 0
        if n_feira:
            despesas.append({"data": d, "categoria": "Feira", "valor": 40.00})
        for i in range(n_online + n_feira):
            feira = i >= n_online
            n_pedido += 1
            cliente = None if rng.random() < 0.30 else rng.choice(NOMES)
            k = rng.choices([1, 2], weights=[70, 30])[0]
            cods = sem_repeticao(rng, [p[0] for p in PRODUTOS], [peso_produto(p[0], d.month) for p in PRODUTOS], k)
            itens = []
            for cod in cods:
                if cod == "P03":
                    q = rng.randint(2, 6)
                elif cod == "P07":
                    q = rng.randint(1, 3)
                else:
                    q = 2 if rng.random() < 0.12 else 1
                itens.append((cod, q))
            # estoque: compra de emergência se faltar, consumo, reposição
            need = {}
            for cod, q in itens:
                for mat, qm in BOM[cod]:
                    need[mat] = need.get(mat, 0) + q * qm
            for mat, qtd in need.items():
                while estoque[mat] < qtd - 1e-9:
                    comprar(mat, d)
                estoque[mat] = round(estoque[mat] - qtd, 6)
            for mat in need:
                if estoque[mat] < MAT[mat][5]:
                    comprar(mat, d)
            # pagamento
            if feira:
                forma = rng.choices(["pix", "dinheiro", "cartao"], weights=[45, 40, 15])[0]
            else:
                forma = rng.choices(["pix", "dinheiro", "cartao", "fiado"], weights=[62, 14, 8, 16])[0]
            pg_data, pendente_sempre = None, False
            if forma == "fiado":
                pg_data = d + timedelta(days=rng.randint(7, 35))
                pendente_sempre = rng.random() < 0.06
            total_ped = sum(q * PRECO[c] for c, q in itens)
            for cod, q in itens:
                vendas.append({"pedido": n_pedido, "data": d, "cliente": cliente, "cod": cod, "qtd": q,
                               "preco": PRECO[cod], "forma": forma, "pg_data": pg_data,
                               "pendente_sempre": pendente_sempre})
            if forma == "cartao":
                cartao_mes[(d.year, d.month)] = cartao_mes.get((d.year, d.month), 0) + total_ped
            linhas_mes[(d.year, d.month)] = linhas_mes.get((d.year, d.month), 0) + 1
            if not feira and rng.random() < 0.15:
                despesas.append({"data": d, "categoria": "Entrega", "valor": round(rng.uniform(5, 15), 2)})
        d += timedelta(days=1)

    for mes in range(1, 10):                  # despesas recorrentes de 2025 (jan a set)
        despesas.append({"data": date(2025, mes, 20), "categoria": "DAS MEI", "valor": DAS_MEI_2025})
        despesas.append({"data": date(2025, mes, 5), "categoria": "Internet e celular", "valor": 64.90})
        fim_mes = ultimo_dia(2025, mes)
        if linhas_mes.get((2025, mes)):
            despesas.append({"data": fim_mes, "categoria": "Embalagem", "valor": round(0.9 * linhas_mes[(2025, mes)], 2)})
        if cartao_mes.get((2025, mes)):
            despesas.append({"data": fim_mes, "categoria": "Taxa de maquininha",
                             "valor": round(0.032 * cartao_mes[(2025, mes)], 2)})
        if mes in (5, 8):
            despesas.append({"data": date(2025, mes, 10), "categoria": "Divulgação", "valor": round(rng.uniform(20, 40), 2)})
    despesas.sort(key=lambda x: (x["data"], x["categoria"]))
    return rng, compras, vendas, despesas


# ------------------------------------------------------------------ regras de status
def situacao_em(linha, data_ref):
    """pago ou pendente na data de referência (fiado só vira pago quando o pagamento já ocorreu)."""
    if linha["forma"] != "fiado":
        return "pago"
    if linha["pendente_sempre"] or linha["pg_data"] > data_ref:
        return "pendente"
    return "pago"


# ------------------------------------------------------------------ gabarito
def mes_chave(d):
    return f"{d.year}-{d.month:02d}"


def gabarito_etapa(vendas, compras, despesas, fim):
    vs = [v for v in vendas if v["data"] <= fim]
    cs = [c for c in compras if c["data"] <= fim]
    ds = [x for x in despesas if x["data"] <= fim]
    meses = {}
    for mes in range(1, fim.month + 1):
        k = f"2025-{mes:02d}"
        rec = sum(v["qtd"] * v["preco"] for v in vs if mes_chave(v["data"]) == k)
        recebido = sum(v["qtd"] * v["preco"] for v in vs if mes_chave(v["data"]) == k and situacao_em(v, fim) == "pago")
        comp = sum(c["valor"] for c in cs if mes_chave(c["data"]) == k)
        desp = sum(x["valor"] for x in ds if mes_chave(x["data"]) == k)
        meses[k] = {"receita_bruta": round(rec, 2), "recebido": round(recebido, 2),
                    "a_receber": round(rec - recebido, 2), "compras": round(comp, 2),
                    "despesas": round(desp, 2), "resultado_caixa": round(recebido - comp - desp, 2)}
    # estoque e custos
    materiais = {}
    for cod, m in MAT.items():
        comp_q = sum(c["qtd"] for c in cs if c["material"] == cod)
        comp_v = sum(c["valor"] for c in cs if c["material"] == cod)
        cons = sum(v["qtd"] * q for v in vs for mat, q in BOM[v["cod"]] if mat == cod)
        custo_medio = comp_v / comp_q if comp_q else 0
        saldo = round(comp_q - cons, 3)
        materiais[cod] = {"comprado": round(comp_q, 3), "consumido": round(cons, 3), "estoque": saldo,
                          "custo_medio": round(custo_medio, 4), "total_gasto": round(comp_v, 2),
                          "situacao": "COMPRAR" if saldo < m[5] else "OK"}
    produtos = {}
    for cod in PRECO:
        custo = sum(q * materiais[mat]["custo_medio"] for mat, q in BOM[cod])
        unid = sum(v["qtd"] for v in vs if v["cod"] == cod)
        lucro = PRECO[cod] - custo
        produtos[cod] = {"custo_materiais": round(custo, 4), "lucro_unitario": round(lucro, 4),
                         "margem": round(lucro / PRECO[cod], 6), "unidades_vendidas": unid,
                         "lucro_total": round(unid * lucro, 2)}
    acum, mei = 0.0, {}
    for k, v in meses.items():
        acum += v["receita_bruta"]
        mei[k] = {"receita_bruta": v["receita_bruta"], "acumulado": round(acum, 2),
                  "pct_limite": round(acum / LIMITE_MEI_ANUAL, 6)}
    total = round(acum, 2)
    top_lucro = sorted(produtos, key=lambda c: -produtos[c]["lucro_total"])[:5]
    top_gasto = sorted(materiais, key=lambda c: -materiais[c]["total_gasto"])[:5]
    return {
        "ate": fim.isoformat(), "meses": meses, "materiais": materiais, "produtos": produtos, "mei": mei,
        "totais": {"receita_bruta": total,
                   "recebido": round(sum(v["recebido"] for v in meses.values()), 2),
                   "a_receber": round(sum(v["a_receber"] for v in meses.values()), 2),
                   "compras": round(sum(v["compras"] for v in meses.values()), 2),
                   "despesas": round(sum(v["despesas"] for v in meses.values()), 2),
                   "pedidos": len({v["pedido"] for v in vs}), "linhas_de_venda": len(vs),
                   "entradas_de_material": len(cs), "lancamentos_de_despesa": len(ds),
                   "projecao_anual": round(total / fim.month * 12, 2),
                   "pct_limite_projetado": round(total / fim.month * 12 / LIMITE_MEI_ANUAL, 4)},
        "top5_produtos_lucro_total": top_lucro, "top5_materiais_gasto": top_gasto,
    }


def brl(v):
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pct(v, casas=1):
    return f"{100 * v:.{casas}f}".replace(".", ",") + "%"


def escrever_esperado_md(g, out):
    """Gabarito em formato de leitura (padrão brasileiro) para ela conferir com prints."""
    L = ["# Números esperados (gabarito)", "",
         "> Dados **fictícios**, gerados por `Src/gerar_dados_brutos.py` (semente %d). Use estes números para conferir a sua planilha." % g["semente"],
         "> Para conferir automaticamente: `python Tests/conferir_planilha.py <sua planilha>.xlsx --etapa migracao` (ou `acompanhamento`).", ""]
    c, a = g["caderno"], g["acompanhamento"]
    L += ["## Contagens dos arquivos brutos", "",
          "| Arquivo | Linhas de dados |", "|---|---|",
          f"| `Raw/caderno_vendas_2025.csv` | {c['linhas_vendas']} (em {c['pedidos']} pedidos; {c['linhas_sem_cliente']} sem nome de cliente) |",
          f"| `Raw/caderno_compras_2025.csv` | {c['linhas_compras']} |",
          f"| `Raw/caderno_despesas_2025.csv` | {c['linhas_despesas']} |",
          f"| `Acompanhamento/setembro_2025_vendas.csv` | {a['linhas_vendas']} (em {a['pedidos']} pedidos) |",
          f"| `Acompanhamento/setembro_2025_compras.csv` | {a['linhas_compras']} |",
          f"| `Acompanhamento/setembro_2025_despesas.csv` | {a['linhas_despesas']} |",
          f"| `Acompanhamento/setembro_2025_recebimentos_fiado.csv` | {a['recebimentos_fiado']} |",
          f"| `Pratica/pratica_orientada_vendas.csv` | {g['pratica']['linhas_vendas']} (total {brl(g['pratica']['valor_total'])}; **não entra** nas contas reais) |", "",
          f"Valor somado de todas as linhas do caderno de vendas: **{brl(c['valor_total_das_linhas'])}**.", "",
          "### Os 4 erros de digitação do caderno (não existem na tabela de-para)", "",
          "| Linha no arquivo | Pedido | Como foi digitado | Produto correto |", "|---|---|---|---|"]
    nome = {p[0]: p[1] for p in PRODUTOS}
    for e in c["erros_de_digitacao"]:
        L.append(f"| {e['linha_no_arquivo']} | {e['pedido']} | `{e['descricao_digitada']}` | {e['codigo_correto']} - {nome[e['codigo_correto']]} |")
    for chave, titulo in (("migracao", "Etapa 1: depois de migrar o caderno (janeiro a agosto de 2025)"),
                          ("acompanhamento", "Etapa 2: depois do acompanhamento (janeiro a setembro de 2025)")):
        e = g["etapas"][chave]
        T = e["totais"]
        L += ["", f"## {titulo}", "", "### Totais", "",
              "| Indicador | Valor |", "|---|---|",
              f"| Pedidos / linhas de venda | {T['pedidos']} / {T['linhas_de_venda']} |",
              f"| Receita bruta | {brl(T['receita_bruta'])} |", f"| Recebido | {brl(T['recebido'])} |",
              f"| A receber (fiado em aberto) | {brl(T['a_receber'])} |",
              f"| Compras de material ({T['entradas_de_material']} entradas) | {brl(T['compras'])} |",
              f"| Despesas ({T['lancamentos_de_despesa']} lançamentos) | {brl(T['despesas'])} |",
              f"| Projeção do ano (média x 12) | {brl(T['projecao_anual'])} ({pct(T['pct_limite_projetado'])} do limite do MEI) |", "",
              "### Aba Financas (por mês)", "",
              "| Mês | Receita bruta | Recebido | A receber | Compras | Despesas | Resultado de caixa |", "|---|---|---|---|---|---|---|"]
        for k, v in e["meses"].items():
            L.append(f"| {k} | {brl(v['receita_bruta'])} | {brl(v['recebido'])} | {brl(v['a_receber'])} | {brl(v['compras'])} | {brl(v['despesas'])} | {brl(v['resultado_caixa'])} |")
        L += ["", "### Aba Limite_MEI", "", "| Mês | Receita bruta | Acumulado | % do limite de R$ 81.000,00 |", "|---|---|---|---|"]
        for k, v in e["mei"].items():
            L.append(f"| {k} | {brl(v['receita_bruta'])} | {brl(v['acumulado'])} | {pct(v['pct_limite'], 2)} |")
        L += ["", "### Aba Produtos", "",
              "| Código | Produto | Custo de materiais | Lucro unitário | Margem | Unidades vendidas | Lucro total |", "|---|---|---|---|---|---|---|"]
        for cod, v in e["produtos"].items():
            L.append(f"| {cod} | {nome[cod]} | {brl(v['custo_materiais'])} | {brl(v['lucro_unitario'])} | {pct(v['margem'])} | {v['unidades_vendidas']} | {brl(v['lucro_total'])} |")
        L += ["", "Top 5 por **lucro total**: " + ", ".join(f"{c_} ({nome[c_]})" for c_ in e["top5_produtos_lucro_total"]), "",
              "### Aba Materiais", "",
              "| Código | Material | Comprado | Consumido | Estoque | Custo médio | Total gasto | Situação |", "|---|---|---|---|---|---|---|---|"]
        nm = {m[0]: (m[1], m[2]) for m in MATERIAIS}
        for cod, v in e["materiais"].items():
            L.append(f"| {cod} | {nm[cod][0]} | {qtd_txt(v['comprado'])} | {qtd_txt(v['consumido'])} | {qtd_txt(v['estoque'])} {nm[cod][1]} | {brl(v['custo_medio'])} | {brl(v['total_gasto'])} | {v['situacao']} |")
        L += ["", "Top 5 por **gasto**: " + ", ".join(f"{c_} ({nm[c_][0]})" for c_ in e["top5_materiais_gasto"])]
    (out / "Gabarito" / "ESPERADO.md").write_text("\n".join(L) + "\n", encoding="utf-8")


# ------------------------------------------------------------------ saída (CSV)
def dec(x, casas=2):
    """número com vírgula decimal (padrão brasileiro) e sem zeros à toa nas quantidades."""
    s = f"{x:.{casas}f}"
    return s.replace(".", ",")


def qtd_txt(x):
    return (f"{x:g}").replace(".", ",")


def data_br(d):
    return d.strftime("%d/%m/%Y")


def escrever(caminho, cabecalho, linhas):
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with open(caminho, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(cabecalho)
        w.writerows(linhas)


def valor_sujo(rng, v):
    """Como o valor aparece no caderno: 89,90 | R$ 89,90 | 89,9."""
    base = dec(v)
    r = rng.random()
    if r < 0.30:
        return "R$ " + base
    if r < 0.45 and base.endswith("0"):
        return base[:-1]
    return base


def caso_aleatorio(rng, txt):
    r = rng.random()
    return txt.upper() if r < 0.08 else txt.capitalize() if r < 0.25 else txt


def gerar(semente, saida=None):
    rng, compras, vendas, despesas = simular(semente)
    out = Path(saida) if saida else RAIZ / "Dados_Ficticios"

    # ---- referência (cadastros limpos) e tabelas de-para
    escrever(out / "Referencia" / "produtos.csv", ["codigo", "produto", "categoria", "preco_venda", "tempo_producao_min"],
             [[c, n, cat, dec(p), t] for c, n, cat, p, t in PRODUTOS])
    escrever(out / "Referencia" / "materiais.csv", ["codigo", "material", "unidade", "estoque_minimo", "fornecedor"],
             [[m[0], m[1], m[2], qtd_txt(m[5]), m[6]] for m in MATERIAIS])
    escrever(out / "Referencia" / "ficha_tecnica.csv", ["codigo_produto", "codigo_material", "quantidade_por_unidade"],
             [[p, m, qtd_txt(q)] for p, m, q in FICHA_TECNICA])
    escrever(out / "Referencia" / "de_para_produtos.csv", ["descricao_no_caderno", "codigo_produto"],
             [[v, c] for c, vs in VARIANTES_PRODUTOS.items() for v in vs])
    escrever(out / "Referencia" / "de_para_materiais.csv", ["descricao_no_caderno", "codigo_material"],
             [[v, c] for c, vs in VARIANTES_MATERIAIS.items() for v in vs])
    escrever(out / "Referencia" / "de_para_despesas.csv", ["descricao_no_caderno", "categoria"],
             [[v, c] for c, vs in VARIANTES_DESPESAS.items() for v in vs])
    escrever(out / "Referencia" / "de_para_pagamento.csv", ["como_aparece_no_caderno", "forma_padrao"],
             [[v, c] for c, vs in VARIANTES_PAGAMENTO.items() for v in vs])

    # ---- caderno (jan a ago) = dados BRUTOS e "sujos"
    v_cad = [v for v in vendas if v["data"] <= FIM_CADERNO]
    pedidos_cad = []
    linhas_cad = []
    for v in v_cad:
        variante = rng.choice(VARIANTES_PRODUTOS[v["cod"]])
        forma_txt = rng.choice(VARIANTES_PAGAMENTO[v["forma"]])
        if v["forma"] == "fiado":
            pago = (not v["pendente_sempre"]) and v["pg_data"] <= FIM_CADERNO
            obs = f"recebido {v['pg_data'].strftime('%d/%m')}" if pago else "em aberto"
        else:
            obs = ""
        data_txt = v["data"].strftime("%d/%m") if rng.random() < 0.18 else data_br(v["data"])
        linhas_cad.append([v["pedido"], data_txt, v["cliente"] or "", variante,
                           "" if v["qtd"] == 1 and rng.random() < 0.6 else v["qtd"],
                           valor_sujo(rng, v["qtd"] * v["preco"]), caso_aleatorio(rng, forma_txt), obs])
        pedidos_cad.append(v)
    # troca 4 descrições por erros de digitação (cada um num produto correspondente)
    erros_info = []
    for typo, cod in ERROS_DE_DIGITACAO:
        candidatas = [i for i, v in enumerate(pedidos_cad) if v["cod"] == cod and v["data"].month in (3, 4, 5, 6)]
        i = rng.choice(candidatas)
        erros_info.append({"linha_no_arquivo": i + 2, "pedido": pedidos_cad[i]["pedido"],
                           "descricao_digitada": typo, "codigo_correto": cod})
        linhas_cad[i][3] = typo
    escrever(out / "Raw" / "caderno_vendas_2025.csv",
             ["pedido", "data", "cliente", "descricao", "qtd", "valor", "pagamento", "obs"], linhas_cad)

    c_cad = [c for c in compras if c["data"] <= FIM_CADERNO]
    escrever(out / "Raw" / "caderno_compras_2025.csv", ["data", "material", "qtd", "valor", "fornecedor", "obs"],
             [[data_br(c["data"]) if rng.random() > 0.15 else c["data"].strftime("%d/%m"),
               rng.choice(VARIANTES_MATERIAIS[c["material"]]), qtd_txt(c["qtd"]), valor_sujo(rng, c["valor"]),
               c["fornecedor"].lower() if rng.random() < 0.2 else c["fornecedor"], ""] for c in c_cad])

    d_cad = [x for x in despesas if x["data"] <= FIM_CADERNO]
    escrever(out / "Raw" / "caderno_despesas_2025.csv", ["data", "descricao", "valor"],
             [[data_br(x["data"]) if rng.random() > 0.15 else x["data"].strftime("%d/%m"),
               rng.choice(VARIANTES_DESPESAS[x["categoria"]]), valor_sujo(rng, x["valor"])] for x in d_cad])

    # ---- acompanhamento (setembro) = já digitado na planilha (com códigos)
    v_set = [v for v in vendas if v["data"] > FIM_CADERNO]
    escrever(out / "Acompanhamento" / "setembro_2025_vendas.csv",
             ["pedido", "data", "codigo_produto", "qtd", "forma_pagamento", "situacao", "cliente"],
             [[v["pedido"], data_br(v["data"]), v["cod"], v["qtd"], v["forma"], situacao_em(v, FIM), v["cliente"] or ""]
              for v in v_set])
    c_set = [c for c in compras if c["data"] > FIM_CADERNO]
    escrever(out / "Acompanhamento" / "setembro_2025_compras.csv",
             ["data", "codigo_material", "qtd", "valor_total", "fornecedor"],
             [[data_br(c["data"]), c["material"], qtd_txt(c["qtd"]), dec(c["valor"]), c["fornecedor"]] for c in c_set])
    d_set = [x for x in despesas if x["data"] > FIM_CADERNO]
    escrever(out / "Acompanhamento" / "setembro_2025_despesas.csv", ["data", "categoria", "descricao", "valor"],
             [[data_br(x["data"]), x["categoria"], VARIANTES_DESPESAS[x["categoria"]][0], dec(x["valor"])] for x in d_set])
    receb = {}
    for v in v_cad:       # pedidos de fiado que estavam "em aberto" no caderno e foram pagos em setembro
        if v["forma"] == "fiado" and not v["pendente_sempre"] and FIM_CADERNO < v["pg_data"] <= FIM:
            receb[v["pedido"]] = v["pg_data"]
    escrever(out / "Acompanhamento" / "setembro_2025_recebimentos_fiado.csv", ["pedido", "data_recebimento"],
             [[p, data_br(d)] for p, d in sorted(receb.items())])

    # ---- prática orientada (a artesã registra vendas e entradas FICTÍCIAS na capacitação)
    pratica_v = [(1, "22/08/2025", "P07", 3, "pix", "pago"), (1, "22/08/2025", "P03", 2, "pix", "pago"),
                 (2, "22/08/2025", "P01", 1, "dinheiro", "pago"), (3, "23/08/2025", "P05", 1, "fiado", "pendente"),
                 (4, "25/08/2025", "P13", 2, "pix", "pago"), (4, "25/08/2025", "P04", 1, "pix", "pago"),
                 (5, "26/08/2025", "P10", 1, "cartao", "pago"), (6, "27/08/2025", "P07", 5, "dinheiro", "pago")]
    escrever(out / "Pratica" / "pratica_orientada_vendas.csv",
             ["pedido_treino", "data", "codigo_produto", "qtd", "forma_pagamento", "situacao"],
             [list(x) for x in pratica_v])
    escrever(out / "Pratica" / "pratica_orientada_compras.csv", ["data", "codigo_material", "qtd", "valor_total"],
             [["22/08/2025", "M03", 5, dec(46.00)], ["22/08/2025", "M10", 25, dec(19.50)],
              ["26/08/2025", "M01", 2, dec(54.00)], ["27/08/2025", "M11", 5, dec(53.00)]])
    pratica_total = sum(q * PRECO[c] for _, _, c, q, _, _ in pratica_v)

    # ---- gabarito
    g = {"semente": semente, "limite_mei_anual": LIMITE_MEI_ANUAL, "das_mei_2025": DAS_MEI_2025,
         "etapas": {"migracao": gabarito_etapa(vendas, compras, despesas, FIM_CADERNO),
                    "acompanhamento": gabarito_etapa(vendas, compras, despesas, FIM)},
         "caderno": {"linhas_vendas": len(linhas_cad), "pedidos": len({v["pedido"] for v in v_cad}),
                     "linhas_compras": len(c_cad), "linhas_despesas": len(d_cad),
                     "linhas_sem_cliente": sum(1 for l in linhas_cad if l[2] == ""),
                     "erros_de_digitacao": erros_info,
                     "valor_total_das_linhas": round(sum(v["qtd"] * v["preco"] for v in v_cad), 2)},
         "acompanhamento": {"linhas_vendas": len(v_set), "pedidos": len({v["pedido"] for v in v_set}),
                            "linhas_compras": len(c_set), "linhas_despesas": len(d_set),
                            "recebimentos_fiado": len(receb)},
         "pratica": {"linhas_vendas": len(pratica_v), "valor_total": round(pratica_total, 2)}}
    (out / "Gabarito").mkdir(parents=True, exist_ok=True)
    (out / "Gabarito" / "esperado.json").write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding="utf-8")

    escrever_esperado_md(g, out)

    # ---- TRAVA DE SEGURANÇA DO MEI
    receita_ano = g["etapas"]["acompanhamento"]["totais"]["receita_bruta"]
    maior_mes = max(m["receita_bruta"] for m in g["etapas"]["acompanhamento"]["meses"].values())
    proj = g["etapas"]["acompanhamento"]["totais"]["projecao_anual"]
    if receita_ano > LIMITE_MEI_ANUAL or maior_mes > MEDIA_MENSAL_REF or proj > LIMITE_MEI_ANUAL * 0.70:
        raise SystemExit(f"TRAVA DO MEI: faturamento jan-set R$ {receita_ano:,.2f}, maior mês R$ {maior_mes:,.2f}, "
                         f"projeção anual R$ {proj:,.2f}. Reduza o volume de vendas do gerador.")
    return g


def main():
    ap = argparse.ArgumentParser(description="Gera os dados FICTÍCIOS e o gabarito do Projeto de Extensão IV.")
    ap.add_argument("--semente", type=int, default=42)
    ap.add_argument("--saida", default=None, help="pasta de saída (padrão: Dados_Ficticios/)")
    args = ap.parse_args()
    g = gerar(args.semente, args.saida)
    a, m = g["etapas"]["acompanhamento"], g["etapas"]["migracao"]
    print("Dados fictícios gerados em Dados_Ficticios/ (semente %d)" % args.semente)
    print("caderno: vendas=%d (pedidos=%d) compras=%d despesas=%d" % (
        g["caderno"]["linhas_vendas"], g["caderno"]["pedidos"], g["caderno"]["linhas_compras"], g["caderno"]["linhas_despesas"]))
    print("setembro: vendas=%d compras=%d despesas=%d recebimentos de fiado=%d" % (
        g["acompanhamento"]["linhas_vendas"], g["acompanhamento"]["linhas_compras"],
        g["acompanhamento"]["linhas_despesas"], g["acompanhamento"]["recebimentos_fiado"]))
    print("receita jan-ago: R$ %.2f | jan-set: R$ %.2f | projeção do ano: R$ %.2f (%.1f%% do limite do MEI)" % (
        m["totais"]["receita_bruta"], a["totais"]["receita_bruta"], a["totais"]["projecao_anual"],
        100 * a["totais"]["pct_limite_projetado"]))


if __name__ == "__main__":
    main()
