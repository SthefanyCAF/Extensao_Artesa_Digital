"""Gera os dados FICTÍCIOS do Projeto de Extensão VI (banco de dados e painel) e o gabarito.

O Projeto VI continua o Ateliê Ponto Feito (fictício) dos capítulos IV e V. Este gerador chama o simulador do capítulo V
(que por sua vez chama o do IV) e o estende até 17/09/2026, o fim do período do projeto:

    jan/2025 a set/2025   -> capítulo IV (planilha de controle)
    out/2025 a 09/04/2026 -> capítulo V, histórico (preços antigos, SEM origem da venda)
    10/04 a 24/04/2026    -> capítulo V, 15 dias de monitoramento (preços novos, COM origem)
    25/04 a 17/09/2026    -> capítulo VI (preços novos, COM origem e, agora, o tipo de cliente e a nota fiscal)

Saída (tudo em CSV, o que a artesã "tinha em planilhas"): Dados_Ficticios/Planilhas_Origem/
Gabarito (calculado direto da simulação, sem passar pelo banco): Dados_Ficticios/Gabarito/esperado_vi.json

TRAVA DO MEI: recusa a base se 2025 passar de R$ 81.000,00, se algum mês passar de R$ 6.750,00 ou se a projeção de 2026
(ritmo do ano até 17/09) passar de 90% do limite.

Uso (na pasta do capítulo):   python Src/gerar_dados_vi.py
Só usa a biblioteca padrão do Python (3.9+). Mesma semente, mesmos arquivos.
"""
import argparse
import json
import random
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ.parent / "02-Projeto_V_Precificacao_e_Canais" / "Src"))
import gerar_dados_v as V  # noqa: E402
G4 = V.G4

FIM_VI = date(2026, 9, 17)               # último dia do período do projeto
INICIO_VI_REAL = date(2026, 7, 10)       # início das ações do projeto (cronograma de 10 semanas)
INICIO_REGISTRO_CLIENTE = date(2026, 4, 25)   # a partir daqui a planilha passa a registrar tipo de cliente e nota fiscal
SEMENTE_CLIENTE = 4242                   # sorteio do tipo de cliente (separado do simulador, para não mexer nos outros dados)
LIMITE_MEI = V.LIMITE_MEI
SEM_ORIGEM = V.SEM_ORIGEM
DATA_PRE, DATA_POS = date(2026, 7, 20), date(2026, 9, 14)

# Formulário: (pergunta, nota antes, nota depois). Escala 1 a 5 (5 = melhor), exceto as horas. VALORES DE DEMONSTRAÇÃO.
FORM_ESCALA = [
    ("Consigo controlar o estoque sem dificuldade", 2, 4),
    ("Consigo analisar minhas vendas sem dificuldade", 2, 4),
    ("Tenho confiança para usar ferramentas digitais", 2, 3),
    ("Tenho clareza sobre quais produtos dão mais lucro", 1, 5),
]
HORAS_ANTES, HORAS_DEPOIS = 3.0, 1.8     # horas por semana gastas com o controle manual (demonstração)
FORM_POS = [("Estou satisfeita com o painel", 4), ("Consigo usar o painel sozinha", 4)]
ABERTA_ANTES = "Quero ver, de uma vez só, quanto vendi no mês e qual peça compensa fazer."
ABERTA_DEPOIS = "Aumentar a letra do gráfico de origem das vendas e lembrar dos pedidos que faltam entregar."
CHECKLIST = [   # tarefa observada ao final da capacitação, feita sozinha?  (demonstração)
    ("Abrir o link do painel no celular", True),
    ("Trocar o período (mês) no filtro", True),
    ("Ler o faturamento e o produto mais vendido", True),
    ("Ler a origem das vendas e a margem dos produtos", True),
    ("Registrar uma nova venda", False),   # com apoio: é o que o relatório também descreve
]


def brl(v):
    return G4.brl(v)


def tipo_cliente(vendas):
    """Sorteia PF/PJ e a situação da nota fiscal só para os pedidos a partir de 25/04/2026 (ordem fixa, semente própria)."""
    rng = random.Random(SEMENTE_CLIENTE)
    por_pedido = {}
    for v in vendas:
        por_pedido.setdefault(v["pedido"], []).append(v)
    for ped in sorted(por_pedido):
        linhas = por_pedido[ped]
        if linhas[0]["data"] < INICIO_REGISTRO_CLIENTE:
            for v in linhas:
                v["tipo_cliente"], v["nota_fiscal"] = "", ""      # ainda não registrado
            continue
        total = sum(v["qtd"] * v["preco"] for v in linhas)
        pj = rng.random() < (0.15 if total >= 100 else 0.03)
        if pj:
            nota = "emitida" if rng.random() < 0.85 else "pendente"
        else:
            rng.random()      # mantém o mesmo número de sorteios por pedido
            nota = "não se aplica"
        for v in linhas:
            v["tipo_cliente"], v["nota_fiscal"] = ("PJ" if pj else "PF"), nota


def simular(semente=42):
    sim = V.simular_v(semente, FIM_VI)
    vendas = []
    for v in sim["vendas_iv"] + sim["hist_vendas"]:      # capítulo IV (jan a set/2025) + capítulo V (out/2025 a 09/04/2026)
        vendas.append(dict(v, origem=SEM_ORIGEM))
    vendas += [dict(v) for v in sim["mon_vendas"]] + [dict(v) for v in sim["vi_vendas"]]
    vendas.sort(key=lambda v: (v["data"], v["pedido"]))
    tipo_cliente(vendas)
    # custos médios com TODAS as compras até 17/09 e a calculadora do capítulo V com esses custos
    compras = sim["todas_compras"]
    cm = {}
    for cod in G4.MAT:
        q = sum(c["qtd"] for c in compras if c["material"] == cod)
        t = sum(c["valor"] for c in compras if c["material"] == cod)
        cm[cod] = t / q if q else G4.MAT[cod][3]
    calc = V.calcular_precos(cm, sim["precos_aplicados"])
    return {"vendas": vendas, "compras": compras, "despesas": sim["todas_despesas"], "estoque": sim["estoque_final"],
            "custos_medios": cm, "calc": calc, "precos": sim["precos_aplicados"]}


def gabarito(sim):
    vendas, calc = sim["vendas"], sim["calc"]
    taxa = V.PARAM["taxa_transacao"]
    val = lambda v: round(v["qtd"] * v["preco"], 2)       # noqa: E731
    por_mes, por_prod, por_canal = {}, {}, {}
    for v in vendas:
        m = v["data"].strftime("%Y-%m")
        d = por_mes.setdefault(m, {"faturamento": 0.0, "pedidos": set()})
        d["faturamento"] += val(v)
        d["pedidos"].add(v["pedido"])
        p = por_prod.setdefault(v["cod"], {"unidades": 0, "faturamento": 0.0})
        p["unidades"] += v["qtd"]
        p["faturamento"] += val(v)
        if v["origem"] != SEM_ORIGEM:
            c = por_canal.setdefault(v["origem"], {"pedidos": set(), "faturamento": 0.0})
            c["pedidos"].add(v["pedido"])
            c["faturamento"] += val(v)
    mensal = {m: {"faturamento": round(d["faturamento"], 2), "pedidos": len(d["pedidos"])} for m, d in sorted(por_mes.items())}
    ranking = {}
    for cod, p in por_prod.items():
        custo = round(calc[cod]["custo_total"], 2)     # o banco guarda o custo com 2 casas
        # a "sobra" usa o preço de cada venda (o histórico tem preços antigos) e o custo atual da calculadora
        sobra = round(sum(round(val(v) * (1 - taxa) - v["qtd"] * custo, 2) for v in vendas if v["cod"] == cod), 2)
        ranking[cod] = {"unidades": p["unidades"], "faturamento": round(p["faturamento"], 2), "custo_producao": custo, "sobra": sobra}
    total_canal = sum(c["faturamento"] for c in por_canal.values())
    origem = {k: {"pedidos": len(c["pedidos"]), "faturamento": round(c["faturamento"], 2),
                  "pct": round(c["faturamento"] / total_canal, 6)} for k, c in sorted(por_canal.items())}
    fat_ano = {}
    for v in vendas:
        fat_ano[v["data"].year] = fat_ano.get(v["data"].year, 0.0) + val(v)
    fat_ano = {a: round(t, 2) for a, t in fat_ano.items()}
    ultima = max(v["data"] for v in vendas if v["data"].year == 2026)       # a view usa a data da última venda do ano
    dias_2026 = (ultima - date(2026, 1, 1)).days + 1
    proj = round(fat_ano[2026] / dias_2026 * 365, 2)
    pend = sorted({v["pedido"] for v in vendas if v["nota_fiscal"] == "pendente"})
    n_pj = len({v["pedido"] for v in vendas if v["tipo_cliente"] == "PJ"})
    est_baixo = sorted(c for c, q in sim["estoque"].items() if q < G4.MAT[c][5])
    mat = {c: {"custo_unitario": round(sim["custos_medios"][c], 4), "qtd_estoque": round(sim["estoque"][c], 3)} for c in G4.MAT}
    esc_antes = [a for _, a, _ in FORM_ESCALA]
    esc_dep = [b for _, _, b in FORM_ESCALA]
    return {
        "periodo": {"inicio": "2025-01-01", "fim": FIM_VI.isoformat()},
        "contagens": {"vendas_linhas": len(vendas), "pedidos": len({v["pedido"] for v in vendas}),
                      "produtos": len(G4.PRODUTOS), "materiais": len(G4.MATERIAIS), "compras": len(sim["compras"]),
                      "despesas": len(sim["despesas"]), "feedback_linhas": 2 * (len(FORM_ESCALA) + 2) + 2 + len(FORM_POS) + 2 - 2,
                      "vendas_com_origem": sum(1 for v in vendas if v["origem"] != SEM_ORIGEM)},
        "faturamento_total": round(sum(val(v) for v in vendas), 2),
        "faturamento_por_ano": fat_ano,
        "mensal": mensal,
        "ranking": ranking,
        "produto_mais_vendido": max(ranking, key=lambda c: (ranking[c]["unidades"], c)),
        "produto_mais_lucrativo": max(ranking, key=lambda c: ranking[c]["sobra"]),
        "origem": origem,
        "mei": {"limite": LIMITE_MEI, "acumulado_2026": fat_ano[2026], "pct_2026": round(fat_ano[2026] / LIMITE_MEI, 6),
                "projecao_2026_ritmo_do_ano": proj, "pct_projecao": round(proj / LIMITE_MEI, 6),
                "total_2025": fat_ano[2025], "maior_mes": max(d["faturamento"] for d in mensal.values())},
        "notas_fiscais": {"pedidos_pj": n_pj, "pedidos_com_nota_pendente": pend},
        "estoque_abaixo_do_minimo": est_baixo,
        "materiais": mat,
        "indicadores": {"horas_antes": HORAS_ANTES, "horas_depois": HORAS_DEPOIS,
                        "reducao_tempo": round(1 - HORAS_DEPOIS / HORAS_ANTES, 6),
                        "media_escala_antes": round(sum(esc_antes) / len(esc_antes), 2),
                        "media_escala_depois": round(sum(esc_dep) / len(esc_dep), 2),
                        "satisfacao": FORM_POS[0][1],
                        "tarefas_sozinha": sum(1 for _, ok in CHECKLIST if ok), "tarefas_total": len(CHECKLIST)},
    }


def trava_mei(g):
    m = g["mei"]
    if m["total_2025"] > LIMITE_MEI or m["maior_mes"] > V.MEDIA_MENSAL_REF or m["pct_projecao"] > 0.9:
        raise SystemExit("TRAVA DO MEI: o volume de vendas passaria do limite. Reduza o movimento no gerador.")


def feedback_linhas():
    L = []
    for momento, data in (("antes", DATA_PRE), ("depois", DATA_POS)):
        i = 0 if momento == "antes" else 1
        for q, a, b in FORM_ESCALA:
            L.append([momento, G4.data_br(data), q, "", G4.dec((a, b)[i], 0)])
        L.append([momento, G4.data_br(data), "Horas por semana gastas com o controle manual", "", G4.dec((HORAS_ANTES, HORAS_DEPOIS)[i], 1)])
    L.append(["antes", G4.data_br(DATA_PRE), "O que você espera deste projeto? (aberta)", ABERTA_ANTES, ""])
    for q, n in FORM_POS:
        L.append(["depois", G4.data_br(DATA_POS), q, "", G4.dec(n, 0)])
    L.append(["depois", G4.data_br(DATA_POS), "Sugestões de melhoria (aberta)", ABERTA_DEPOIS, ""])
    return L


def gerar(semente=42, saida=None):
    out = Path(saida) if saida else RAIZ / "Dados_Ficticios"
    sim = simular(semente)
    g = gabarito(sim)
    g["contagens"]["feedback_linhas"] = len(feedback_linhas())
    trava_mei(g)
    o = out / "Planilhas_Origem"
    G4.escrever(o / "parametros.csv", ["chave", "valor", "descricao"],
                [["taxa_transacao", G4.dec(V.PARAM["taxa_transacao"], 4), "taxa média de maquininha e Pix sobre o preço (a mesma da calculadora do capítulo V)"],
                 ["margem_desejada", G4.dec(V.PARAM["margem_desejada"], 4), "sobra que ela quer ter, depois de pagar tudo, inclusive o próprio trabalho"],
                 ["limite_mei_anual", G4.dec(LIMITE_MEI, 2), "limite anual de faturamento do MEI em 2025 e 2026"]])
    G4.escrever(o / "produtos.csv", ["codigo", "produto", "categoria", "preco_venda", "custo_producao", "tempo_producao_min"],
                [[c, n, cat, G4.dec(sim["precos"][c]), G4.dec(sim["calc"][c]["custo_total"]), t] for c, n, cat, _p, t in G4.PRODUTOS])
    G4.escrever(o / "materiais.csv", ["codigo", "material", "unidade", "custo_unitario", "qtd_estoque", "estoque_minimo"],
                [[m[0], m[1], m[2], G4.dec(sim["custos_medios"][m[0]], 4), G4.qtd_txt(round(sim["estoque"][m[0]], 3)), G4.qtd_txt(m[5])]
                 for m in G4.MATERIAIS])
    G4.escrever(o / "vendas.csv", ["pedido", "data", "codigo_produto", "qtd", "preco_unitario", "origem", "forma_pagamento", "tipo_cliente", "nota_fiscal"],
                [[v["pedido"], G4.data_br(v["data"]), v["cod"], v["qtd"], G4.dec(v["preco"]), v["origem"], v["forma"], v["tipo_cliente"], v["nota_fiscal"]]
                 for v in sim["vendas"]])
    G4.escrever(o / "compras.csv", ["data", "codigo_material", "qtd", "valor_total", "fornecedor"],
                [[G4.data_br(c["data"]), c["material"], G4.qtd_txt(c["qtd"]), G4.dec(c["valor"]), c["fornecedor"]] for c in sim["compras"]])
    G4.escrever(o / "despesas.csv", ["data", "categoria", "valor"],
                [[G4.data_br(x["data"]), x["categoria"], G4.dec(x["valor"])] for x in sim["despesas"]])
    G4.escrever(o / "feedback.csv", ["momento", "data", "pergunta", "resposta", "valor_numerico"], feedback_linhas())
    (out / "Gabarito").mkdir(parents=True, exist_ok=True)
    (out / "Gabarito" / "esperado_vi.json").write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding="utf-8")
    return g


def main():
    ap = argparse.ArgumentParser(description="Gera os dados FICTÍCIOS e o gabarito do Projeto de Extensão VI.")
    ap.add_argument("--semente", type=int, default=42)
    ap.add_argument("--saida", default=None, help="pasta de saída (padrão: Dados_Ficticios/)")
    a = ap.parse_args()
    g = gerar(a.semente, a.saida)
    c, m = g["contagens"], g["mei"]
    print("Dados fictícios do Projeto VI gerados (semente %d)" % a.semente)
    print("vendas=%d linhas (%d pedidos) | produtos=%d materiais=%d compras=%d despesas=%d feedback=%d" % (
        c["vendas_linhas"], c["pedidos"], c["produtos"], c["materiais"], c["compras"], c["despesas"], c["feedback_linhas"]))
    print("faturamento total: R$ %.2f | 2026 até 17/09: R$ %.2f (%.1f%% do limite) | projeção: R$ %.2f (%.1f%%)" % (
        g["faturamento_total"], m["acumulado_2026"], 100 * m["pct_2026"], m["projecao_2026_ritmo_do_ano"], 100 * m["pct_projecao"]))


if __name__ == "__main__":
    main()
