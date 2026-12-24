"""Gera os dados FICTÍCIOS do Projeto de Extensão V (precificação e canais digitais) e o gabarito.

O Projeto V continua o Ateliê Ponto Feito (fictício) do Projeto IV: o gerador reaproveita o catálogo, as
fichas técnicas e o histórico de janeiro a setembro de 2025 do capítulo IV (semente 42) e simula o que veio depois:

    out/2025 a 09/04/2026  -> histórico continuado na planilha (preços antigos, sem registro da origem da venda)
    10/04 a 24/04/2026     -> os 15 dias de monitoramento (preços da calculadora, origem de cada venda, tempo por canal)

TRAVA DE SEGURANÇA DO MEI: o gerador recusa a base se o faturamento de 2025 passar de R$ 81.000,00, se algum mês
passar de R$ 6.750,00, ou se a projeção de 2026 (ritmo atual E ritmo dos 15 dias de monitoramento) passar de
R$ 81.000,00 x 90%.

Uso (na pasta do capítulo):
    python Src/gerar_dados_v.py
    python Src/gerar_dados_v.py --semente 42

Só usa a biblioteca padrão do Python (3.9+). Mesma semente = mesmos arquivos.
"""
import argparse
import csv
import json
import math
import random
import sys
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ.parent / "01-Projeto_IV_Excel" / "Src"))
import gerar_dados_brutos as G4  # noqa: E402  (capítulo IV: catálogo, fichas e histórico até set/2025)

# ------------------------------------------------------------------ calendário do projeto
INICIO_V = date(2025, 10, 1)
FIM_HIST = date(2026, 4, 9)          # data da ação (09/04/2026): último dia com os preços antigos
MON_INI = date(2026, 4, 10)          # começa o monitoramento de 15 dias
MON_FIM = date(2026, 4, 24)
ANTES_INI = date(2026, 3, 26)        # os 15 dias ANTES (26/03 a 09/04) para comparar
LIMITE_MEI = G4.LIMITE_MEI_ANUAL     # R$ 81.000,00 (2025 e 2026)
MEDIA_MENSAL_REF = G4.MEDIA_MENSAL_REF
DAS_2026 = 82.05                     # comércio/indústria 2026: 5% de R$ 1.621,00 (R$ 81,05) + R$ 1,00

# ------------------------------------------------------------------ parâmetros da calculadora (decisões da artesã)
PARAMETROS = [
    # chave, valor, unidade, observação
    ("valor_hora", 8.00, "R$/hora", "quanto ela quer receber por hora de trabalho (decisão dela)"),
    ("margem_desejada", 0.20, "% do preço", "sobra que ela quer ter depois de pagar tudo, inclusive o próprio trabalho"),
    ("taxa_transacao", 0.025, "% do preço", "taxa média de transação digital (maquininha, link de pagamento) sobre o preço"),
    ("horas_produtivas_mes", 80, "horas/mês", "horas que ela dedica à produção por mês (usadas para ratear os custos fixos)"),
    ("embalagem_por_unidade", 0.90, "R$/unidade", "sacolinha, etiqueta e cartão por peça vendida"),
    ("teto_reajuste", 0.15, "% por ciclo", "no máximo quanto o preço sobe de uma vez (reajuste gradual, para não assustar a clientela)"),
]
CUSTOS_FIXOS = [   # (descrição, valor mensal)
    ("Internet e celular", 64.90),
    ("DAS MEI (2026)", DAS_2026),
    ("Divulgação (média)", 30.00),
]
CANAIS = ["WhatsApp", "Instagram", "Feira local", "Indicação", "Encomenda presencial"]
CANAIS_DIGITAIS = ["WhatsApp", "Instagram"]
SEM_ORIGEM = "Não registrado"
# Com a semente 42 o programa soma 2075 à semente da fase V: foi o valor que deu uma amostra equilibrada de 15 dias
# (todos os canais com pelo menos 1 pedido e variação moderada). Dados fictícios: é uma escolha de demonstração, declarada.
DESLOCAMENTO_SEMENTE = 2075
UPLIFT_DIGITAL = 1.0   # 1,0 = NÃO se assume ganho extra de movimento por causa dos canais (demonstração conservadora)

FEEDBACK = [   # pergunta, nota ANTES, nota DEPOIS  (valores de demonstração, 1 a 5)
    ("Sei quanto ganho em cada peça que vendo", 2, 5),
    ("Me sinto segura para definir o preço de uma peça nova", 2, 4),
    ("Consigo mostrar meus produtos pelo celular (catálogo, WhatsApp, Instagram)", 1, 4),
    ("Sei de onde vêm os meus clientes", 1, 5),
    ("Consigo usar a planilha de preços sozinha", 1, 4),
]
DESCRICOES = {   # (descrição técnica para o catálogo, medidas de exemplo, materiais, prazo em dias)
    "P01": ("Bolsa de mão em crochê com forro de tecido, zíper e alça resistente.", "20 x 18 cm", "Fio de algodão, forro de tecido", 5),
    "P02": ("Bolsa grande em crochê com forro, zíper e alça reforçada; cabe caderno e garrafa.", "32 x 28 cm", "Fio de algodão, forro de tecido", 8),
    "P03": ("Sousplat redondo em crochê de barbante, protege a mesa e dá charme ao jantar.", "35 cm de diâmetro", "Barbante cru", 2),
    "P04": ("Jogo com 4 porta-copos em crochê de algodão.", "10 cm de diâmetro cada", "Fio de algodão", 2),
    "P05": ("Urso de amigurumi com olhos de segurança, enchimento de fibra antialérgica.", "22 cm de altura", "Linha para amigurumi, fibra", 4),
    "P06": ("Coelho de amigurumi com olhos de segurança, enchimento de fibra antialérgica.", "24 cm de altura", "Linha para amigurumi, fibra", 4),
    "P07": ("Chaveiro de crochê com argola metálica; várias cores.", "8 cm", "Linha para amigurumi", 1),
    "P08": ("Painel de macramê para parede, com argola de madeira.", "40 x 25 cm", "Barbante cru, argola de madeira", 3),
    "P09": ("Porta-vaso de macramê para pendurar, acompanha argola de madeira.", "70 cm de comprimento", "Barbante cru, argola de madeira", 3),
    "P10": ("Tapete redondo de barbante, trama firme e lavável à mão.", "60 cm de diâmetro", "Barbante cru", 6),
    "P11": ("Cesto organizador de barbante, ótimo para banheiro, sala e quarto de bebê.", "22 x 20 cm", "Barbante cru", 3),
    "P12": ("Kit com 10 chaveiros de crochê, ideal para lembrancinha de festa.", "10 chaveiros de 8 cm", "Linha para amigurumi, argolas", 7),
    "P13": ("Gorro de crochê em lã acrílica macia, para adulto.", "tamanho único (adulto)", "Lã acrílica baby", 3),
    "P14": ("Manta de bebê em lã acrílica baby, macia e quentinha.", "80 x 100 cm", "Lã acrílica baby", 10),
}

PARAM = {k: v for k, v, _, _ in PARAMETROS}
FIXO_MES = round(sum(v for _, v in CUSTOS_FIXOS), 2)


# ------------------------------------------------------------------ simulação do histórico continuado e do monitoramento
def estoque_inicial_v(semente_iv=42):
    """Saldo de cada material no fim de setembro/2025 (comprado - consumido no capítulo IV)."""
    _, compras, vendas, _ = G4.simular(semente_iv)
    est = {m[0]: 0.0 for m in G4.MATERIAIS}
    for c in compras:
        est[c["material"]] += c["qtd"]
    for v in vendas:
        for mat, q in G4.BOM[v["cod"]]:
            est[mat] -= v["qtd"] * q
    return {k: round(v, 6) for k, v in est.items()}, max(v["pedido"] for v in vendas), vendas


def preco_material(rng, cod, d):
    meses = (d.year - 2025) * 12 + d.month - 1
    base = G4.MAT[cod][3] * (1 + 0.005 * meses) * rng.uniform(0.96, 1.04)
    if d >= date(2026, 1, 1):          # o barbante e o algodão encareceram na virada do ano
        base *= {"M01": 1.12, "M02": 1.06}.get(cod, 1.0)
    return base


def calcular_precos(custos_medios, precos_atuais):
    """A CALCULADORA (versão Python, é o gabarito da planilha). Devolve {cod: dict}."""
    taxa, marg = PARAM["taxa_transacao"], PARAM["margem_desejada"]
    fixo_hora = FIXO_MES / PARAM["horas_produtivas_mes"]
    out = {}
    for cod, _nome, _cat, preco, minutos in G4.PRODUTOS:
        horas = minutos / 60.0
        material = sum(q * custos_medios[m] for m, q in G4.BOM[cod])
        mao = horas * PARAM["valor_hora"]
        fixos = horas * fixo_hora
        emb = PARAM["embalagem_por_unidade"]
        custo = material + mao + fixos + emb
        margem_atual = (preco * (1 - taxa) - custo) / preco
        sug_bruto = custo / (1 - taxa - marg)
        sugerido = round(math.ceil(round(sug_bruto, 9)) - 0.10, 2)
        if sugerido <= preco:
            aplicado = preco
        else:
            teto = math.floor(round(preco * (1 + PARAM["teto_reajuste"]) + 0.1, 9)) - 0.10
            aplicado = round(max(preco, min(sugerido, teto)), 2)
        margem_nova = (aplicado * (1 - taxa) - custo) / aplicado
        out[cod] = {"horas": round(horas, 6), "material": round(material, 4), "mao_de_obra": round(mao, 4),
                    "fixos": round(fixos, 4), "embalagem": emb, "custo_total": round(custo, 4),
                    "preco_atual": preco, "margem_atual": round(margem_atual, 6), "preco_sugerido": sugerido,
                    "preco_aplicado": aplicado, "margem_nova": round(margem_nova, 6),
                    "status": "OK" if margem_atual >= marg else "REAJUSTAR",
                    "reajuste_pct": round(aplicado / preco - 1, 6)}
    return out


def simular_v(semente, ate=None):
    """Simula o histórico e o monitoramento do capítulo V.

    `ate` (opcional, usado pelo capítulo VI): continua a simulação depois dos 15 dias de monitoramento, até essa data,
    com os preços novos e a origem de cada venda registrada. É uma 3ª fase que roda DEPOIS das anteriores: com `ate=None`
    (padrão) nada muda e os arquivos do capítulo V saem idênticos.
    """
    est, ult_pedido, vendas_iv = estoque_inicial_v()
    rng = random.Random(semente + DESLOCAMENTO_SEMENTE)
    estoque = dict(est)
    compras, vendas, despesas = [], [], []
    cartao_mes, linhas_mes = {}, {}
    n_pedido = ult_pedido

    def comprar(cod, d):
        qtd = G4.MAT[cod][4]
        preco = preco_material(rng, cod, d)
        compras.append({"data": d, "material": cod, "qtd": qtd, "valor": round(qtd * round(preco, 2), 2),
                        "fornecedor": G4.MAT[cod][6]})
        estoque[cod] = round(estoque[cod] + qtd, 6)

    def rodar(d_ini, d_fim, precos, monitorar, uplift):
        nonlocal n_pedido
        d = d_ini
        while d <= d_fim:
            mm = G4.mult_mes(d.month)
            n_online = G4.poisson(rng, 0.75 * mm * G4.mult_dia(d) * (uplift if monitorar else 1.0))
            n_feira = G4.poisson(rng, 3.5 * mm ** 0.5) if G4.dia_de_feira(d) else 0
            if n_feira:
                despesas.append({"data": d, "categoria": "Feira", "valor": 40.00})
            for i in range(n_online + n_feira):
                feira = i >= n_online
                n_pedido += 1
                cliente = None if rng.random() < 0.30 else rng.choice(G4.NOMES)
                k = rng.choices([1, 2], weights=[70, 30])[0]
                cods = G4.sem_repeticao(rng, [p[0] for p in G4.PRODUTOS],
                                        [G4.peso_produto(p[0], d.month) for p in G4.PRODUTOS], k)
                itens = []
                for cod in cods:
                    q = rng.randint(2, 6) if cod == "P03" else rng.randint(1, 3) if cod == "P07" else (2 if rng.random() < 0.12 else 1)
                    itens.append((cod, q))
                need = {}
                for cod, q in itens:
                    for mat, qm in G4.BOM[cod]:
                        need[mat] = need.get(mat, 0) + q * qm
                for mat, qtd in need.items():
                    while estoque[mat] < qtd - 1e-9:
                        comprar(mat, d)
                    estoque[mat] = round(estoque[mat] - qtd, 6)
                for mat in need:
                    if estoque[mat] < G4.MAT[mat][5]:
                        comprar(mat, d)
                if feira:
                    forma = rng.choices(["pix", "dinheiro", "cartao"], weights=[45, 40, 15])[0]
                else:
                    forma = rng.choices(["pix", "dinheiro", "cartao", "fiado"], weights=[62, 14, 8, 16])[0]
                if monitorar:
                    origem = "Feira local" if feira else None   # a origem dos pedidos online é sorteada depois (cotas)
                else:
                    origem = SEM_ORIGEM
                total = 0.0
                for cod, q in itens:
                    vendas.append({"pedido": n_pedido, "data": d, "cod": cod, "qtd": q, "preco": precos[cod],
                                   "forma": forma, "origem": origem, "cliente": cliente})
                    total += q * precos[cod]
                if forma == "cartao":
                    cartao_mes[(d.year, d.month)] = cartao_mes.get((d.year, d.month), 0) + total
                linhas_mes[(d.year, d.month)] = linhas_mes.get((d.year, d.month), 0) + len(itens)
                if not feira and rng.random() < 0.15:
                    despesas.append({"data": d, "categoria": "Entrega", "valor": round(rng.uniform(5, 15), 2)})
            d += timedelta(days=1)

    # --- parte 1: histórico continuado (preços antigos, sem origem)
    precos_antigos = {p[0]: p[3] for p in G4.PRODUTOS}
    rodar(INICIO_V, FIM_HIST, precos_antigos, False, 1.0)
    # despesas recorrentes (somente o que já aconteceu até 09/04/2026)
    d = date(2025, 10, 1)
    while d <= FIM_HIST:
        ano, mes = d.year, d.month
        das = G4.DAS_MEI_2025 if ano == 2025 else DAS_2026
        for dia, cat, val in ((5, "Internet e celular", 64.90), (20, "DAS MEI", das)):
            if date(ano, mes, dia) <= FIM_HIST:
                despesas.append({"data": date(ano, mes, dia), "categoria": cat, "valor": val})
        fim_mes = G4.ultimo_dia(ano, mes)
        if fim_mes <= FIM_HIST:
            if linhas_mes.get((ano, mes)):
                despesas.append({"data": fim_mes, "categoria": "Embalagem", "valor": round(0.9 * linhas_mes[(ano, mes)], 2)})
            if cartao_mes.get((ano, mes)):
                despesas.append({"data": fim_mes, "categoria": "Taxa de maquininha",
                                 "valor": round(0.032 * cartao_mes[(ano, mes)], 2)})
        if (ano, mes) in ((2025, 12), (2026, 3)):
            despesas.append({"data": date(ano, mes, 10), "categoria": "Divulgação", "valor": round(rng.uniform(25, 40), 2)})
        d = date(ano + (mes == 12), mes % 12 + 1, 1)
    despesas.sort(key=lambda x: (x["data"], x["categoria"]))
    hist_vendas = list(vendas)
    hist_compras = [c for c in compras if c["data"] <= FIM_HIST]
    hist_desp = [x for x in despesas if x["data"] <= FIM_HIST]

    # --- calculadora (usa o custo médio de TODAS as compras do histórico continuado)
    custos_medios = {}
    for cod in G4.MAT:
        q = sum(c["qtd"] for c in hist_compras if c["material"] == cod)
        v = sum(c["valor"] for c in hist_compras if c["material"] == cod)
        custos_medios[cod] = v / q if q else G4.MAT[cod][3]   # sem compra no período: usa o preço-base
    calc = calcular_precos(custos_medios, precos_antigos)
    precos_novos = {c: calc[c]["preco_aplicado"] for c in calc}

    # --- parte 2: os 15 dias de monitoramento (preços novos, origem registrada, mais movimento no digital)
    rodar(MON_INI, MON_FIM, precos_novos, True, UPLIFT_DIGITAL)
    mon_vendas = [v for v in vendas if v["data"] >= MON_INI]
    # origem dos pedidos online: cotas (4 WhatsApp : 3 Instagram : 2 Indicação : 1 Encomenda presencial), em ordem sorteada,
    # para que a amostra pequena (15 dias) não dependa de um sorteio azarado
    pedidos_online = sorted({v["pedido"] for v in mon_vendas if v["origem"] is None})
    pool = []
    while len(pool) < len(pedidos_online):
        ciclo = ["WhatsApp"] * 4 + ["Instagram"] * 3 + ["Indicação"] * 2 + ["Encomenda presencial"]
        rng.shuffle(ciclo)
        pool += ciclo
    origem_ped = dict(zip(pedidos_online, pool))
    for v in mon_vendas:
        if v["origem"] is None:
            v["origem"] = origem_ped[v["pedido"]]

    # --- tempo investido por canal (minutos por dia)
    tempo = []
    d = MON_INI
    while d <= MON_FIM:
        tempo.append({"data": d, "canal": "WhatsApp", "minutos": rng.choice([20, 25, 30, 35, 40, 45])})
        tempo.append({"data": d, "canal": "Instagram", "minutos": rng.choice([30, 35, 40, 45, 50, 60])})
        if G4.dia_de_feira(d):
            tempo.append({"data": d, "canal": "Feira local", "minutos": 240})
        d += timedelta(days=1)
    resultado = {"hist_vendas": hist_vendas, "hist_compras": hist_compras, "hist_desp": hist_desp,
                 "mon_vendas": mon_vendas, "tempo": tempo, "custos_medios": custos_medios, "calc": calc,
                 "vendas_iv": vendas_iv}
    if ate is not None:
        resultado.update(_fase_vi(rng, rodar, vendas, compras, despesas, estoque, cartao_mes, linhas_mes, precos_novos, ate))
    return resultado


def _fase_vi(rng, rodar, vendas, compras, despesas, estoque, cartao_mes, linhas_mes, precos_novos, ate):
    """3ª fase (capítulo VI): de 25/04/2026 até `ate`, com preços novos e origem registrada em todas as vendas."""
    n0 = len(vendas)
    rodar(MON_FIM + timedelta(days=1), ate, precos_novos, True, 1.0)
    novas = vendas[n0:]
    pedidos_online = sorted({v["pedido"] for v in novas if v["origem"] is None})
    pool = []
    while len(pool) < len(pedidos_online):
        ciclo = ["WhatsApp"] * 4 + ["Instagram"] * 3 + ["Indicação"] * 2 + ["Encomenda presencial"]
        rng.shuffle(ciclo)
        pool += ciclo
    origem_ped = dict(zip(pedidos_online, pool))
    for v in novas:
        if v["origem"] is None:
            v["origem"] = origem_ped[v["pedido"]]
    # despesas recorrentes que o capítulo V ainda não tinha (abril em diante, até `ate`)
    d = date(2026, 4, 1)
    while d <= ate:
        ano, mes = d.year, d.month
        for dia, cat, val in ((5, "Internet e celular", 64.90), (20, "DAS MEI", DAS_2026)):
            quando = date(ano, mes, dia)
            if MON_FIM < quando <= ate:
                despesas.append({"data": quando, "categoria": cat, "valor": val})
        fim_mes = G4.ultimo_dia(ano, mes)
        if fim_mes <= ate:
            if linhas_mes.get((ano, mes)):
                despesas.append({"data": fim_mes, "categoria": "Embalagem", "valor": round(0.9 * linhas_mes[(ano, mes)], 2)})
            if cartao_mes.get((ano, mes)):
                despesas.append({"data": fim_mes, "categoria": "Taxa de maquininha", "valor": round(0.032 * cartao_mes[(ano, mes)], 2)})
        if (ano, mes) == (2026, 8) and date(2026, 8, 10) <= ate:
            despesas.append({"data": date(2026, 8, 10), "categoria": "Divulgação", "valor": round(rng.uniform(25, 40), 2)})
        d = date(ano + (mes == 12), mes % 12 + 1, 1)
    despesas.sort(key=lambda x: (x["data"], x["categoria"]))
    return {"vi_vendas": novas, "todas_compras": list(compras), "todas_despesas": list(despesas),
            "estoque_final": dict(estoque), "precos_aplicados": dict(precos_novos)}


# ------------------------------------------------------------------ gabarito
def brl(v):
    return G4.brl(v)


def receita(vs):
    return round(sum(v["qtd"] * v["preco"] for v in vs), 2)


def gabarito(sim, semente):
    hv, hc, hd = sim["hist_vendas"], sim["hist_compras"], sim["hist_desp"]
    mv, tempo, calc = sim["mon_vendas"], sim["tempo"], sim["calc"]
    # custo médio de referência do capítulo IV (jan a set/2025)
    ref_iv = G4.gabarito_etapa(*(lambda r: (r[2], r[1], r[3]))(G4.simular(42)), G4.FIM)
    mat = {}
    for cod, m in G4.MAT.items():
        q = sum(c["qtd"] for c in hc if c["material"] == cod)
        v = sum(c["valor"] for c in hc if c["material"] == cod)
        cm = v / q
        cref = ref_iv["materiais"][cod]["custo_medio"]
        mat[cod] = {"comprado": round(q, 3), "total_gasto": round(v, 2), "custo_medio": round(cm, 4),
                    "custo_medio_iv": round(cref, 4), "variacao": round(cm / cref - 1, 6),
                    "encarecendo": "SIM" if cm / cref - 1 > 0.08 else "NÃO"}
    # ranking do histórico
    rank = {}
    for cod, c in calc.items():
        un = sum(v["qtd"] for v in hv if v["cod"] == cod)
        rec = round(sum(v["qtd"] * v["preco"] for v in hv if v["cod"] == cod), 2)
        sobra = round(un * (c["preco_atual"] * (1 - PARAM["taxa_transacao"]) - c["custo_total"]), 2)
        rank[cod] = {"unidades": un, "receita": rec, "sobra_estimada": sobra}
    for c in rank:   # igual à função RANK do Excel: empates dividem a mesma posição
        rank[c]["posicao_unidades"] = 1 + sum(1 for o in rank.values() if o["unidades"] > rank[c]["unidades"])
    # origem (monitoramento)
    origem = {}
    for canal in CANAIS:
        vs = [v for v in mv if v["origem"] == canal]
        rec = receita(vs)
        minutos = sum(t["minutos"] for t in tempo if t["canal"] == canal)
        ped = len({v["pedido"] for v in vs})
        origem[canal] = {"pedidos": ped, "linhas": len(vs), "unidades": sum(v["qtd"] for v in vs), "receita": rec,
                         "ticket_medio": round(rec / ped, 2) if ped else 0, "minutos": minutos,
                         "receita_por_hora": round(rec / (minutos / 60), 2) if minutos else None}
    rec_mon = receita(mv)
    for canal in CANAIS:
        origem[canal]["pct_receita"] = round(origem[canal]["receita"] / rec_mon, 6) if rec_mon else 0
    # antes x depois (15 dias cada)
    antes = [v for v in hv if ANTES_INI <= v["data"] <= FIM_HIST]
    antes_dep = {"antes": {"periodo": f"{ANTES_INI.isoformat()} a {FIM_HIST.isoformat()}", "pedidos": len({v['pedido'] for v in antes}),
                           "unidades": sum(v["qtd"] for v in antes), "receita": receita(antes)},
                 "depois": {"periodo": f"{MON_INI.isoformat()} a {MON_FIM.isoformat()}", "pedidos": len({v['pedido'] for v in mv}),
                            "unidades": sum(v["qtd"] for v in mv), "receita": rec_mon}}
    antes_dep["variacao_receita"] = round(rec_mon / antes_dep["antes"]["receita"] - 1, 6)
    # MEI: 2025 (IV jan-set + V out-dez) e 2026
    meses = {}
    for v in sim["vendas_iv"]:
        k = G4.mes_chave(v["data"])
        meses[k] = meses.get(k, 0) + v["qtd"] * v["preco"]
    for v in hv + mv:
        k = G4.mes_chave(v["data"])
        meses[k] = meses.get(k, 0) + v["qtd"] * v["preco"]
    meses = {k: round(x, 2) for k, x in sorted(meses.items())}
    ano25 = round(sum(x for k, x in meses.items() if k.startswith("2025")), 2)
    ano26 = round(sum(x for k, x in meses.items() if k.startswith("2026")), 2)
    dias = (MON_FIM - date(2026, 1, 1)).days + 1
    proj_ritmo = round(ano26 / dias * 365, 2)
    proj_stress = round(rec_mon / 15 * 365, 2)
    mei = {"por_mes": meses, "total_2025": ano25, "pct_2025": round(ano25 / LIMITE_MEI, 6),
           "acumulado_2026_ate_24abr": ano26, "pct_2026_ate_24abr": round(ano26 / LIMITE_MEI, 6),
           "dias_decorridos_2026": dias, "projecao_2026_ritmo_do_ano": proj_ritmo,
           "pct_projecao_ritmo": round(proj_ritmo / LIMITE_MEI, 6),
           "projecao_2026_ritmo_dos_15_dias": proj_stress, "pct_projecao_15_dias": round(proj_stress / LIMITE_MEI, 6)}
    cal_status = {"produtos_ok_antes": sum(1 for c in calc.values() if c["status"] == "OK"),
                  "produtos_a_reajustar": sum(1 for c in calc.values() if c["status"] == "REAJUSTAR"),
                  "produtos_ok_depois": sum(1 for c in calc.values() if c["margem_nova"] >= PARAM["margem_desejada"] - 1e-9)}
    fb = {"media_antes": round(sum(a for _, a, _ in FEEDBACK) / len(FEEDBACK), 2),
          "media_depois": round(sum(b for _, _, b in FEEDBACK) / len(FEEDBACK), 2)}
    return {"semente": semente, "parametros": PARAM, "custo_fixo_mensal": FIXO_MES,
            "contagens": {"vendas_hist_linhas": len(hv), "vendas_hist_pedidos": len({v["pedido"] for v in hv}),
                          "compras_hist": len(hc), "despesas_hist": len(hd), "vendas_mon_linhas": len(mv),
                          "vendas_mon_pedidos": len({v["pedido"] for v in mv}), "tempo_linhas": len(tempo)},
            "materiais": mat, "calculadora": calc, "calculadora_resumo": cal_status, "ranking": rank,
            "origem": origem, "receita_monitoramento": rec_mon, "antes_depois": antes_dep, "mei": mei,
            "feedback": fb, "tempo_total_min": {c: sum(t["minutos"] for t in tempo if t["canal"] == c) for c in CANAIS}}


def trava_mei(g):
    m = g["mei"]
    mensal_max = max(m["por_mes"].values())
    if (m["total_2025"] > LIMITE_MEI or mensal_max > MEDIA_MENSAL_REF
            or m["projecao_2026_ritmo_do_ano"] > 0.9 * LIMITE_MEI or m["projecao_2026_ritmo_dos_15_dias"] > 0.9 * LIMITE_MEI):
        raise SystemExit(f"TRAVA DO MEI: 2025 = R$ {m['total_2025']:,.2f}; maior mês = R$ {mensal_max:,.2f}; projeções 2026 = "
                         f"R$ {m['projecao_2026_ritmo_do_ano']:,.2f} / R$ {m['projecao_2026_ritmo_dos_15_dias']:,.2f}. "
                         "Reduza o volume de vendas do gerador.")


# ------------------------------------------------------------------ saída
def escrever(caminho, cabecalho, linhas):
    G4.escrever(caminho, cabecalho, linhas)


def gerar(semente=42, saida=None):
    out = Path(saida) if saida else RAIZ / "Dados_Ficticios"
    sim = simular_v(semente)
    g = gabarito(sim, semente)
    trava_mei(g)

    escrever(out / "Referencia" / "produtos.csv", ["codigo", "produto", "categoria", "preco_venda", "tempo_producao_min"],
             [[c, n, cat, G4.dec(p), t] for c, n, cat, p, t in G4.PRODUTOS])
    escrever(out / "Referencia" / "materiais.csv", ["codigo", "material", "unidade", "estoque_minimo", "fornecedor", "custo_medio_cap_IV"],
             [[m[0], m[1], m[2], G4.qtd_txt(m[5]), m[6], G4.dec(g["materiais"][m[0]]["custo_medio_iv"], 4)] for m in G4.MATERIAIS])
    escrever(out / "Referencia" / "ficha_tecnica.csv", ["codigo_produto", "codigo_material", "quantidade_por_unidade"],
             [[p, m, G4.qtd_txt(q)] for p, m, q in G4.FICHA_TECNICA])
    escrever(out / "Referencia" / "parametros.csv", ["parametro", "valor", "unidade", "observacao"],
             [[k, G4.dec(v, 4) if isinstance(v, float) and v < 1 else G4.dec(v, 2), u, o] for k, v, u, o in PARAMETROS])
    escrever(out / "Referencia" / "custos_fixos.csv", ["descricao", "valor_mensal"],
             [[d, G4.dec(v)] for d, v in CUSTOS_FIXOS])
    escrever(out / "Historico" / "vendas_out2025_a_abr2026.csv",
             ["pedido", "data", "codigo_produto", "qtd", "preco_unitario", "forma_pagamento"],
             [[v["pedido"], G4.data_br(v["data"]), v["cod"], v["qtd"], G4.dec(v["preco"]), v["forma"]] for v in sim["hist_vendas"]])
    escrever(out / "Historico" / "compras_out2025_a_abr2026.csv", ["data", "codigo_material", "qtd", "valor_total", "fornecedor"],
             [[G4.data_br(c["data"]), c["material"], G4.qtd_txt(c["qtd"]), G4.dec(c["valor"]), c["fornecedor"]] for c in sim["hist_compras"]])
    escrever(out / "Historico" / "despesas_out2025_a_abr2026.csv", ["data", "categoria", "valor"],
             [[G4.data_br(x["data"]), x["categoria"], G4.dec(x["valor"])] for x in sim["hist_desp"]])
    escrever(out / "Monitoramento" / "vendas_15_dias.csv",
             ["pedido", "data", "codigo_produto", "qtd", "preco_unitario", "origem", "forma_pagamento"],
             [[v["pedido"], G4.data_br(v["data"]), v["cod"], v["qtd"], G4.dec(v["preco"]), v["origem"], v["forma"]] for v in sim["mon_vendas"]])
    escrever(out / "Monitoramento" / "tempo_por_canal.csv", ["data", "canal", "minutos"],
             [[G4.data_br(t["data"]), t["canal"], t["minutos"]] for t in sim["tempo"]])
    escrever(out / "Monitoramento" / "feedback_antes_depois.csv", ["pergunta", "nota_antes", "nota_depois"],
             [[p, a, b] for p, a, b in FEEDBACK])
    nome = {p[0]: p for p in G4.PRODUTOS}
    escrever(out / "Catalogo" / "catalogo_digital.csv",
             ["codigo", "produto", "categoria", "descricao", "medidas_exemplo", "materiais", "prazo_dias", "preco_atual", "foto_arquivo", "disponivel"],
             [[c, nome[c][1], nome[c][2], DESCRICOES[c][0], DESCRICOES[c][1], DESCRICOES[c][2], DESCRICOES[c][3],
               G4.dec(g["calculadora"][c]["preco_aplicado"]), f"fotos/{c}_FOTO_REAL_AQUI.jpg", "sim"] for c in nome])
    (out / "Gabarito").mkdir(parents=True, exist_ok=True)
    (out / "Gabarito" / "esperado.json").write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding="utf-8")
    escrever_esperado_md(g, out)
    return g


def pct(v, c=1):
    return G4.pct(v, c)


def escrever_esperado_md(g, out):
    nome = {p[0]: p[1] for p in G4.PRODUTOS}
    nm = {m[0]: m[1] for m in G4.MATERIAIS}
    c = g["contagens"]
    L = ["# Números esperados do Projeto V (gabarito)", "",
         "> Dados **fictícios**, gerados por `Src/gerar_dados_v.py` (semente %d). Use estes números para conferir a sua planilha." % g["semente"],
         "> Conferência automática: `python Tests/conferir_planilha.py 02-Precificacao/Precificacao_Artesa.xlsx` (salve a planilha no Excel antes).", "",
         "## Contagens dos arquivos", "", "| Arquivo | Linhas de dados |", "|---|---|",
         f"| `Historico/vendas_out2025_a_abr2026.csv` | {c['vendas_hist_linhas']} (em {c['vendas_hist_pedidos']} pedidos) |",
         f"| `Historico/compras_out2025_a_abr2026.csv` | {c['compras_hist']} |",
         f"| `Historico/despesas_out2025_a_abr2026.csv` | {c['despesas_hist']} |",
         f"| `Monitoramento/vendas_15_dias.csv` | {c['vendas_mon_linhas']} (em {c['vendas_mon_pedidos']} pedidos) |",
         f"| `Monitoramento/tempo_por_canal.csv` | {c['tempo_linhas']} |", "",
         "## Parâmetros usados na calculadora", "", "| Parâmetro | Valor |", "|---|---|"]
    P = g["parametros"]
    L += [f"| Valor da hora de trabalho | {brl(P['valor_hora'])} |", f"| Margem desejada | {pct(P['margem_desejada'])} |",
          f"| Taxa de transação digital | {pct(P['taxa_transacao'])} |", f"| Horas produtivas por mês | {P['horas_produtivas_mes']} |",
          f"| Embalagem por unidade | {brl(P['embalagem_por_unidade'])} |", f"| Teto de reajuste por ciclo | {pct(P['teto_reajuste'], 0)} |",
          f"| Custos fixos por mês | {brl(g['custo_fixo_mensal'])} (R$ {G4.dec(g['custo_fixo_mensal'] / P['horas_produtivas_mes'], 4)} por hora) |", "",
          "## Aba Materiais: custo médio atual x capítulo IV", "",
          "| Código | Material | Custo médio atual | Custo médio no cap. IV | Variação | Encarecendo (> 8%)? |", "|---|---|---|---|---|---|"]
    for k, v in g["materiais"].items():
        L.append(f"| {k} | {nm[k]} | {brl(v['custo_medio'])} | {brl(v['custo_medio_iv'])} | {pct(v['variacao'])} | {v['encarecendo']} |")
    L += ["", "## Aba Calculadora", "",
          "| Código | Produto | Material | Mão de obra | Fixos | Custo total | Preço atual | Margem real atual | Preço sugerido | Preço aplicado | Margem nova | Situação |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, v in g["calculadora"].items():
        L.append(f"| {k} | {nome[k]} | {brl(v['material'])} | {brl(v['mao_de_obra'])} | {brl(v['fixos'])} | {brl(v['custo_total'])} | {brl(v['preco_atual'])} | "
                 f"{pct(v['margem_atual'])} | {brl(v['preco_sugerido'])} | {brl(v['preco_aplicado'])} | {pct(v['margem_nova'])} | {v['status']} |")
    r = g["calculadora_resumo"]
    L += ["", f"Produtos com margem real dentro da meta ANTES: **{r['produtos_ok_antes']} de 14**; a reajustar: **{r['produtos_a_reajustar']}**; "
          f"dentro da meta DEPOIS do reajuste (com teto): **{r['produtos_ok_depois']} de 14**.", "",
          "## Aba Ranking (histórico out/2025 a 09/04/2026, preços antigos)", "",
          "| Posição (unidades) | Código | Produto | Unidades | Receita | Sobra estimada |", "|---|---|---|---|---|---|"]
    for k in sorted(g["ranking"], key=lambda x: (g["ranking"][x]["posicao_unidades"], x)):
        v = g["ranking"][k]
        L.append(f"| {v['posicao_unidades']} | {k} | {nome[k]} | {v['unidades']} | {brl(v['receita'])} | {brl(v['sobra_estimada'])} |")
    L += ["", "## Aba Origem_Vendas (10/04 a 24/04/2026)", "",
          "| Canal | Pedidos | Unidades | Receita | % da receita | Ticket médio | Minutos investidos | Receita por hora |", "|---|---|---|---|---|---|---|---|"]
    for k, v in g["origem"].items():
        rh = brl(v["receita_por_hora"]) if v["receita_por_hora"] is not None else "sem tempo registrado"
        L.append(f"| {k} | {v['pedidos']} | {v['unidades']} | {brl(v['receita'])} | {pct(v['pct_receita'])} | {brl(v['ticket_medio'])} | {v['minutos']} | {rh} |")
    ad = g["antes_depois"]
    L += ["", f"Receita total dos 15 dias de monitoramento: **{brl(g['receita_monitoramento'])}** ({ad['depois']['pedidos']} pedidos).", "",
          "### Antes x depois (15 dias cada)", "", "| Período | Pedidos | Unidades | Receita |", "|---|---|---|---|",
          f"| Antes (26/03 a 09/04) | {ad['antes']['pedidos']} | {ad['antes']['unidades']} | {brl(ad['antes']['receita'])} |",
          f"| Depois (10/04 a 24/04) | {ad['depois']['pedidos']} | {ad['depois']['unidades']} | {brl(ad['depois']['receita'])} |",
          f"| Variação da receita | | | {pct(ad['variacao_receita'])} |", "",
          "## Aba Limite_MEI_2026", "", "| Mês | Receita bruta |", "|---|---|"]
    for k, v in g["mei"]["por_mes"].items():
        L.append(f"| {k} | {brl(v)} |")
    m = g["mei"]
    L += ["", f"- Total de 2025: **{brl(m['total_2025'])}** ({pct(m['pct_2025'], 2)} do limite de R$ 81.000,00).",
          f"- Acumulado de 2026 até 24/04: **{brl(m['acumulado_2026_ate_24abr'])}** ({pct(m['pct_2026_ate_24abr'], 2)} do limite).",
          f"- Projeção de 2026 no ritmo do ano ({m['dias_decorridos_2026']} dias): **{brl(m['projecao_2026_ritmo_do_ano'])}** ({pct(m['pct_projecao_ritmo'])} do limite).",
          f"- Projeção de 2026 se TODO o ano tivesse o ritmo dos 15 dias de monitoramento (teste de estresse): **{brl(m['projecao_2026_ritmo_dos_15_dias'])}** ({pct(m['pct_projecao_15_dias'])} do limite).", "",
          "## Aba Feedback", "", f"Média antes: **{str(g['feedback']['media_antes']).replace('.', ',')}** · média depois: **{str(g['feedback']['media_depois']).replace('.', ',')}** (valores de demonstração).", ""]
    (out / "Gabarito" / "ESPERADO.md").write_text("\n".join(L), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Gera os dados FICTÍCIOS e o gabarito do Projeto de Extensão V.")
    ap.add_argument("--semente", type=int, default=42)
    ap.add_argument("--saida", default=None, help="pasta de saída (padrão: Dados_Ficticios/)")
    a = ap.parse_args()
    g = gerar(a.semente, a.saida)
    c, m = g["contagens"], g["mei"]
    print("Dados fictícios do Projeto V gerados (semente %d)" % a.semente)
    print("histórico: vendas=%d (pedidos=%d) compras=%d despesas=%d | monitoramento: vendas=%d (pedidos=%d)" % (
        c["vendas_hist_linhas"], c["vendas_hist_pedidos"], c["compras_hist"], c["despesas_hist"], c["vendas_mon_linhas"], c["vendas_mon_pedidos"]))
    print("receita 2025: R$ %.2f | 2026 até 24/04: R$ %.2f | projeção 2026: R$ %.2f (%.1f%% do limite)" % (
        m["total_2025"], m["acumulado_2026_ate_24abr"], m["projecao_2026_ritmo_do_ano"], 100 * m["pct_projecao_ritmo"]))
    print("receita dos 15 dias: R$ %.2f (antes: R$ %.2f, variação %.1f%%)" % (
        g["receita_monitoramento"], g["antes_depois"]["antes"]["receita"], 100 * g["antes_depois"]["variacao_receita"]))


if __name__ == "__main__":
    main()
