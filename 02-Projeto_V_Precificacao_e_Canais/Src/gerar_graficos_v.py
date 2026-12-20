"""Gera os gráficos de demonstração do capítulo (a partir do gabarito, sem pessoas nem dados pessoais).
Uso: python Src/gerar_graficos_v.py     (precisa de matplotlib)"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parent.parent
g = json.loads((RAIZ / "Dados_Ficticios" / "Gabarito" / "esperado.json").read_text(encoding="utf-8"))
OUT = RAIZ / "Docs" / "imagens"
OUT.mkdir(parents=True, exist_ok=True)
AZ, LA, VD, CZ = "#1F4E5F", "#ED7D31", "#70AD47", "#7F7F7F"
NOMES = {"P01": "Bolsa pequena", "P02": "Bolsa grande", "P03": "Sousplat", "P04": "Porta-copos", "P05": "Urso", "P06": "Coelho",
         "P07": "Chaveiro", "P08": "Painel macramê", "P09": "Porta-vaso", "P10": "Tapete", "P11": "Cesto", "P12": "Kit lembr.",
         "P13": "Gorro", "P14": "Manta"}
RODAPE = "Dados FICTÍCIOS (Ateliê Ponto Feito), gerados por programa. Demonstração, não resultado medido."


def salvar(fig, nome):
    fig.text(0.01, -0.09, RODAPE, fontsize=7, color=CZ)
    fig.savefig(OUT / nome, dpi=150, bbox_inches="tight")
    plt.close(fig)


# 1. margem real antes e depois do reajuste
cods = list(g["calculadora"])
fig, ax = plt.subplots(figsize=(9, 4.6))
x = range(len(cods))
ax.bar([i - 0.2 for i in x], [100 * g["calculadora"][c]["margem_atual"] for c in cods], 0.4, label="Antes (preço atual)", color=CZ)
ax.bar([i + 0.2 for i in x], [100 * g["calculadora"][c]["margem_nova"] for c in cods], 0.4, label="Depois (preço aplicado, com teto de 15%)", color=VD)
ax.axhline(100 * g["parametros"]["margem_desejada"], color=LA, ls="--", label="Meta de margem (20%)")
ax.axhline(0, color="black", lw=0.8)
ax.set_xticks(list(x)); ax.set_xticklabels([NOMES[c] for c in cods], rotation=45, ha="right", fontsize=8)
ax.set_ylabel("Margem real (% do preço), já descontando o trabalho")
ax.set_title("Margem real por produto: antes e depois do 1º ciclo de reajuste")
ax.legend(fontsize=8)
salvar(fig, "grafico_margem_antes_depois.png")

# 2. receita e receita por hora por canal
canais = list(g["origem"])
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.2))
a1.bar(canais, [g["origem"][c]["receita"] for c in canais], color=AZ)
a1.set_title("Receita por origem (10/04 a 24/04/2026)"); a1.set_ylabel("R$")
a1.tick_params(axis="x", rotation=30, labelsize=8)
com_tempo = [c for c in canais if g["origem"][c]["receita_por_hora"] is not None]
a2.bar(com_tempo, [g["origem"][c]["receita_por_hora"] for c in com_tempo], color=LA)
a2.set_title("Receita por hora investida"); a2.set_ylabel("R$ por hora")
a2.tick_params(axis="x", labelsize=8)
fig.suptitle("Origem das vendas e retorno sobre o tempo (Indicação e Encomenda presencial: sem tempo registrado)", fontsize=9)
salvar(fig, "grafico_origem_e_retorno.png")

# 3. ranking de unidades x sobra estimada
ordem = sorted(g["ranking"], key=lambda c: -g["ranking"][c]["unidades"])
fig, ax = plt.subplots(figsize=(9, 4.4))
cores = [VD if g["ranking"][c]["sobra_estimada"] >= 0 else "#C00000" for c in ordem]
ax.bar([NOMES[c] for c in ordem], [g["ranking"][c]["sobra_estimada"] for c in ordem], color=cores)
ax.axhline(0, color="black", lw=0.8)
ax.set_ylabel("Sobra estimada no período (R$)")
ax.set_title("Quem vende mais nem sempre sobra mais: sobra estimada por produto (preços antigos)")
ax.tick_params(axis="x", rotation=45, labelsize=8)
for t in ax.get_xticklabels():
    t.set_ha("right")
salvar(fig, "grafico_ranking_sobra.png")

# 4. limite do MEI
m = g["mei"]
fig, ax = plt.subplots(figsize=(8, 3.8))
rot = ["2025 (ano fechado)", "2026 até 24/04", "Projeção 2026\n(ritmo do ano)", "Projeção 2026\n(ritmo dos 15 dias)"]
val = [m["total_2025"], m["acumulado_2026_ate_24abr"], m["projecao_2026_ritmo_do_ano"], m["projecao_2026_ritmo_dos_15_dias"]]
ax.bar(rot, val, color=[AZ, AZ, VD, LA])
ax.axhline(81000, color="#C00000", ls="--"); ax.text(0.02, 81000 * 1.02, "Limite do MEI: R$ 81.000,00", color="#C00000", fontsize=8)
ax.set_ylim(0, 90000); ax.set_ylabel("R$"); ax.set_title("Faturamento e limite anual do MEI")
for i, v in enumerate(val):
    ax.text(i, v + 1500, f"R$ {v:,.0f}".replace(",", "."), ha="center", fontsize=8)
salvar(fig, "grafico_limite_mei.png")
print("ok", sorted(p.name for p in OUT.glob("*.png")))
