"""Gráficos do README do capítulo VI (lê o banco SQLite). Rodar: python Src/gerar_graficos_vi.py   (precisa de matplotlib)."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import criar_banco  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
IMG = RAIZ / "Docs" / "imagens"
PETROLEO, LARANJA, CINZA, FUNDO = "#1F4E5F", "#D9661F", "#6B7C83", "#FBF7EF"
RODAPE = "Dados FICTÍCIOS (Ateliê Ponto Feito) · demonstração, não é resultado medido"


def base(titulo, fig_size=(9, 5.6)):
    fig, ax = plt.subplots(figsize=fig_size, facecolor=FUNDO)
    ax.set_facecolor(FUNDO)
    ax.set_title(titulo, loc="left", fontsize=14, fontweight="bold", color=PETROLEO)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.text(0.01, 0.01, RODAPE, fontsize=8, color=CINZA)
    return fig, ax


def margem(con):
    linhas = con.execute("SELECT produto, margem_atual, situacao FROM vw_margem_produto ORDER BY margem_atual").fetchall()
    fig, ax = base("Margem de cada peça no preço de hoje (meta: 20%)")
    ax.barh([l[0] for l in linhas], [100 * l[1] for l in linhas], color=[PETROLEO if l[2] == "NA META" else LARANJA for l in linhas])
    ax.axvline(20, color=CINZA, ls="--", lw=1)
    ax.set_xlabel("margem (% do preço, já descontados custo, trabalho e taxas)", color=CINZA)
    for i, l in enumerate(linhas):
        ax.text(100 * l[1] + (0.8 if l[1] >= 0 else -0.8), i, "%.1f%%".replace(".", ",") % (100 * l[1]) if False else ("%.1f%%" % (100 * l[1])).replace(".", ","),
                va="center", ha="left" if l[1] >= 0 else "right", fontsize=9, color=CINZA)
    ax.set_xlim(-18, 52)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(IMG / "grafico_margem_produtos.png", dpi=160, facecolor=FUNDO)


def feedback(con):
    linhas = con.execute("SELECT pergunta, antes, depois FROM vw_feedback_antes_depois WHERE pergunta NOT LIKE 'Horas%' AND antes IS NOT NULL ORDER BY pergunta").fetchall()
    fig, ax = base("Formulário antes e depois (escala de 1 a 5, 5 = melhor)", (9, 4.6))
    y = range(len(linhas))
    ax.barh([i + 0.2 for i in y], [l[1] for l in linhas], height=0.38, color=CINZA, label="antes (20/07)")
    ax.barh([i - 0.2 for i in y], [l[2] for l in linhas], height=0.38, color=PETROLEO, label="depois (14/09)")
    ax.set_yticks(list(y))
    ax.set_yticklabels([l[0] for l in linhas], fontsize=9)
    ax.set_xlim(0, 5.4)
    ax.invert_yaxis()
    ax.legend(frameon=False, loc="lower right")
    for i, l in enumerate(linhas):
        ax.text(l[1] + 0.06, i + 0.2, str(int(l[1])), va="center", fontsize=9, color=CINZA)
        ax.text(l[2] + 0.06, i - 0.2, str(int(l[2])), va="center", fontsize=9, color=PETROLEO)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(IMG / "grafico_feedback_antes_depois.png", dpi=160, facecolor=FUNDO)


def mei(con):
    d = con.execute("SELECT substr(data_venda,1,7) m, SUM(valor_total) FROM Vendas WHERE data_venda >= '2026-01-01' GROUP BY m ORDER BY m").fetchall()
    limite = con.execute("SELECT valor FROM Parametros WHERE chave='limite_mei_anual'").fetchone()[0]
    acum, tot = [], 0
    for _, v in d:
        tot += v
        acum.append(tot)
    fig, ax = base("Limite anual do MEI em 2026: vendido no ano até setembro")
    ax.axhspan(0, 0.7 * limite, color="#2E7D4F", alpha=0.10)
    ax.axhspan(0.7 * limite, 0.9 * limite, color="#B7791F", alpha=0.12)
    ax.axhspan(0.9 * limite, limite, color=LARANJA, alpha=0.15)
    ax.plot([m[-2:] for m, _ in d], acum, marker="o", color=PETROLEO, lw=2.5)
    ax.axhline(limite, color="#B3402A", lw=1.5)
    ax.text(0, limite * 1.02, "limite: R$ 81.000", color="#B3402A", fontsize=10)
    ax.text(len(d) - 1, acum[-1] + 2500, ("R$ %s" % format(round(acum[-1]), ",").replace(",", ".")), ha="right", color=PETROLEO, fontweight="bold")
    ax.set_ylim(0, limite * 1.12)
    ax.set_xlabel("mês de 2026", color=CINZA)
    ax.set_ylabel("R$ acumulado", color=CINZA)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(IMG / "grafico_limite_mei_2026.png", dpi=160, facecolor=FUNDO)


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    con = criar_banco.conectar()
    margem(con)
    feedback(con)
    mei(con)
    con.close()
    print("Gráficos em", IMG)


if __name__ == "__main__":
    main()
