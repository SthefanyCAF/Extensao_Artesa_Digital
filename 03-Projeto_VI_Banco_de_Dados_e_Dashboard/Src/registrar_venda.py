"""Registra UMA venda nova no banco (o passo que a artesã faz "com apoio" no fim da capacitação).

Exemplo:  python Src/registrar_venda.py --produto P07 --qtd 2 --canal WhatsApp --pagamento pix
          python Src/registrar_venda.py --produto P14 --qtd 1 --canal Instagram --pagamento pix --cliente PJ --nota emitida

Mostra o que vai gravar e só grava se você responder "s". O valor total é quantidade x preço de venda do cadastro.
LIMITE (declarado): o estoque de materiais ainda NÃO é baixado por aqui; isso continua na planilha de controle (próxima versão).
"""
import argparse
import sqlite3
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import criar_banco  # noqa: E402

CANAIS = ["WhatsApp", "Instagram", "Feira local", "Indicação", "Encomenda presencial"]
PAGAMENTOS = ["pix", "dinheiro", "cartao", "fiado"]


def registrar(con, codigo_produto, qtd, canal, pagamento, data=None, cliente="PF", nota=None, pedido=None):
    """Grava uma linha em Vendas e devolve (id_venda, pedido, valor_total). Levanta ValueError se algo não fizer sentido."""
    if canal not in CANAIS:
        raise ValueError("Canal inválido: %r. Use um de: %s" % (canal, ", ".join(CANAIS)))
    if pagamento not in PAGAMENTOS:
        raise ValueError("Forma de pagamento inválida: %r. Use um de: %s" % (pagamento, ", ".join(PAGAMENTOS)))
    if qtd <= 0:
        raise ValueError("A quantidade precisa ser maior que zero.")
    if cliente not in ("PF", "PJ"):
        raise ValueError("Tipo de cliente: PF ou PJ.")
    if cliente == "PJ" and nota not in ("emitida", "pendente"):
        raise ValueError("Venda para empresa (PJ): diga se a nota fiscal foi 'emitida' ou está 'pendente'.")
    nota = nota if cliente == "PJ" else "não se aplica"
    p = con.execute("SELECT id_produto, preco_venda FROM Produtos WHERE codigo = ?", (codigo_produto,)).fetchone()
    if p is None:
        raise ValueError("Produto %r não existe no cadastro." % codigo_produto)
    data = data or date.today().isoformat()
    date.fromisoformat(data)       # levanta ValueError se a data for inválida
    if pedido is None:
        pedido = (con.execute("SELECT MAX(pedido) FROM Vendas").fetchone()[0] or 0) + 1
    total = round(qtd * p[1], 2)
    cur = con.execute("INSERT INTO Vendas (pedido, id_produto, data_venda, quantidade, canal_venda, valor_total, forma_pagamento, tipo_cliente, nota_fiscal) "
                      "VALUES (?,?,?,?,?,?,?,?,?)", (pedido, p[0], data, qtd, canal, total, pagamento, cliente, nota))
    con.commit()
    return cur.lastrowid, pedido, total


def main():
    ap = argparse.ArgumentParser(description="Registra uma venda no banco do Ateliê (dados fictícios).")
    ap.add_argument("--produto", required=True, help="código do produto, ex.: P07")
    ap.add_argument("--qtd", type=int, required=True)
    ap.add_argument("--canal", required=True, choices=CANAIS)
    ap.add_argument("--pagamento", required=True, choices=PAGAMENTOS)
    ap.add_argument("--data", default=None, help="AAAA-MM-DD (padrão: hoje)")
    ap.add_argument("--cliente", default="PF", choices=["PF", "PJ"])
    ap.add_argument("--nota", default=None, choices=["emitida", "pendente"])
    ap.add_argument("--banco", default=str(criar_banco.BANCO))
    ap.add_argument("--sim", action="store_true", help="pular a pergunta de confirmação")
    a = ap.parse_args()
    con = criar_banco.conectar(a.banco)
    p = con.execute("SELECT nome, preco_venda FROM Produtos WHERE codigo = ?", (a.produto,)).fetchone()
    if p is None:
        sys.exit("Produto %r não existe no cadastro." % a.produto)
    print("Vai gravar: %d x %s a R$ %.2f = R$ %.2f | %s | %s | cliente %s" % (a.qtd, p[0], p[1], a.qtd * p[1], a.canal, a.pagamento, a.cliente))
    if not a.sim and input("Confere? (s/n) ").strip().lower() != "s":
        sys.exit("Cancelado.")
    try:
        i, ped, total = registrar(con, a.produto, a.qtd, a.canal, a.pagamento, a.data, a.cliente, a.nota)
    except ValueError as e:
        sys.exit("Não gravei: %s" % e)
    print("Venda gravada (linha %d, pedido %d, R$ %.2f)." % (i, ped, total))


if __name__ == "__main__":
    main()
