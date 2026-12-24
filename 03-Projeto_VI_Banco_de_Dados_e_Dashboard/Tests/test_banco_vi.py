"""Testes do Projeto VI: dados, banco, migração, conferência, views, registro de venda e painel.

Rodar (na pasta do capítulo):   python Tests/test_banco_vi.py
Precisa de pandas. Cada teste cria o seu próprio banco temporário (não mexe em Banco/artesa.db).
"""
import json
import shutil
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "Src"))
import conferir_migracao  # noqa: E402
import criar_banco  # noqa: E402
import exportar_views_csv  # noqa: E402
import gerar_dados_vi as G  # noqa: E402
import gerar_dashboard  # noqa: E402
import migrar_para_sqlite as M  # noqa: E402
import registrar_venda  # noqa: E402

GAB = json.loads((RAIZ / "Dados_Ficticios" / "Gabarito" / "esperado_vi.json").read_text(encoding="utf-8"))


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.db = cls.tmp / "t.db"
        cls.con, cls.contagens = M.migrar(cls.db)

    @classmethod
    def tearDownClass(cls):
        cls.con.close()
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def um(self, sql, *a):
        return self.con.execute(sql, a).fetchone()[0]


class TestDados(unittest.TestCase):
    def test_reprodutivel_e_igual_ao_que_esta_no_repositorio(self):
        with tempfile.TemporaryDirectory() as t:
            g = G.gerar(42, t)
            for nome in ("vendas", "produtos", "materiais", "compras", "despesas", "feedback", "parametros"):
                novo = (Path(t) / "Planilhas_Origem" / (nome + ".csv")).read_bytes()
                velho = (RAIZ / "Dados_Ficticios" / "Planilhas_Origem" / (nome + ".csv")).read_bytes()
                self.assertEqual(novo, velho, nome)
        self.assertEqual(json.loads(json.dumps(g)), GAB)

    def test_trava_do_mei_nos_dados(self):
        m = GAB["mei"]
        self.assertLessEqual(m["total_2025"], 81000)
        self.assertLessEqual(m["acumulado_2026"], 81000)
        self.assertLessEqual(m["pct_projecao"], 0.9)
        self.assertLessEqual(m["maior_mes"], 6750)

    def test_trava_do_mei_recusa(self):
        g = json.loads(json.dumps(GAB))
        g["mei"]["pct_projecao"] = 0.95
        with self.assertRaises(SystemExit):
            G.trava_mei(g)

    def test_continua_o_capitulo_v(self):
        # o faturamento de 2025 é o mesmo do gabarito do capítulo V
        v = json.loads((RAIZ.parent / "02-Projeto_V_Precificacao_e_Canais" / "Dados_Ficticios" / "Gabarito" / "esperado.json").read_text(encoding="utf-8"))
        self.assertEqual(GAB["mei"]["total_2025"], v["mei"]["total_2025"])


class TestBanco(Base):
    def test_contagens(self):
        c = GAB["contagens"]
        self.assertEqual(self.contagens["Vendas"], c["vendas_linhas"])
        self.assertEqual(self.contagens["Produtos"], c["produtos"])
        self.assertEqual(self.contagens["Materiais"], c["materiais"])
        self.assertEqual(self.contagens["Feedback"], c["feedback_linhas"])
        self.assertEqual(self.um("SELECT COUNT(DISTINCT pedido) FROM Vendas"), c["pedidos"])

    def test_integridade_e_chaves(self):
        self.assertEqual(self.um("PRAGMA integrity_check"), "ok")
        self.assertEqual(self.con.execute("PRAGMA foreign_key_check").fetchall(), [])

    def test_restricoes_do_banco(self):
        ins = "INSERT INTO Vendas (pedido,id_produto,data_venda,quantidade,canal_venda,valor_total,forma_pagamento) VALUES (?,?,?,?,?,?,?)"
        for args in [(1, 999, "2026-01-01", 1, "WhatsApp", 10, "pix"),         # produto que não existe
                     (1, 1, "01/01/2026", 1, "WhatsApp", 10, "pix"),            # data fora do padrão
                     (1, 1, "2026-01-01", 0, "WhatsApp", 10, "pix"),            # quantidade zero
                     (1, 1, "2026-01-01", 1, "Telegram", 10, "pix"),            # canal que não existe
                     (1, 1, "2026-01-01", 1, "WhatsApp", -5, "pix")]:           # valor negativo
            with self.assertRaises(sqlite3.IntegrityError, msg=str(args)):
                self.con.execute(ins, args)
        self.con.rollback()

    def test_conferencia_100_por_cento(self):
        ok, div = conferir_migracao.conferir(self.db)
        self.assertEqual(div, [])
        self.assertEqual(ok, 816)

    def test_conferencia_detecta_divergencia(self):
        copia = self.tmp / "estragado.db"
        shutil.copy(self.db, copia)
        c = sqlite3.connect(copia)
        c.execute("UPDATE Vendas SET valor_total = valor_total + 1 WHERE id_venda = 10")
        c.execute("DELETE FROM Vendas WHERE id_venda = 20")
        c.commit()
        c.close()
        ok, div = conferir_migracao.conferir(copia)
        self.assertGreaterEqual(len(div), 2)

    def test_migracao_recusa_dado_ruim(self):
        ruim = self.tmp / "ruim"
        shutil.copytree(RAIZ / "Dados_Ficticios" / "Planilhas_Origem", ruim)
        txt = (ruim / "vendas.csv").read_text(encoding="utf-8-sig").replace(";WhatsApp;", ";Telegram;", 1)
        (ruim / "vendas.csv").write_text(txt, encoding="utf-8-sig")
        with self.assertRaises(ValueError):
            M.preparar(ruim)


class TestViews(Base):
    def test_faturamento_mensal(self):
        for ano_mes, fat, ped in self.con.execute("SELECT ano_mes, faturamento, pedidos FROM vw_faturamento_mensal"):
            self.assertAlmostEqual(fat, GAB["mensal"][ano_mes]["faturamento"], 2, ano_mes)
            self.assertEqual(ped, GAB["mensal"][ano_mes]["pedidos"], ano_mes)
        self.assertEqual(self.um("SELECT COUNT(*) FROM vw_faturamento_mensal"), len(GAB["mensal"]))
        self.assertAlmostEqual(self.um("SELECT SUM(faturamento) FROM vw_faturamento_mensal"), GAB["faturamento_total"], 2)

    def test_produto_mais_vendido_e_ranking(self):
        cod = self.um("SELECT codigo_produto FROM vw_produto_ranking WHERE posicao_unidades = 1")
        self.assertEqual(cod, GAB["produto_mais_vendido"])
        for cod, un, fat, sobra in self.con.execute("SELECT codigo_produto, unidades, faturamento, sobra_estimada FROM vw_produto_ranking"):
            r = GAB["ranking"][cod]
            self.assertEqual(un, r["unidades"])
            self.assertAlmostEqual(fat, r["faturamento"], 2)
            self.assertAlmostEqual(sobra, r["sobra"], delta=0.1, msg=cod)

    def test_produto_mais_lucrativo(self):
        self.assertEqual(self.um("SELECT codigo_produto FROM vw_produto_ranking WHERE posicao_sobra = 1"), GAB["produto_mais_lucrativo"])

    def test_origem(self):
        o = {c: (p, f, pc) for c, p, f, pc in self.con.execute("SELECT canal, pedidos, faturamento, pct_faturamento FROM vw_origem_vendas")}
        self.assertEqual(set(o), set(GAB["origem"]))
        self.assertNotIn("Não registrado", o)
        for c, v in GAB["origem"].items():
            self.assertEqual(o[c][0], v["pedidos"])
            self.assertAlmostEqual(o[c][1], v["faturamento"], 2)
        self.assertAlmostEqual(sum(x[2] for x in o.values()), 1.0, 4)

    def test_margem(self):
        for cod, nome, margem, sit in self.con.execute("SELECT codigo_produto, produto, margem_atual, situacao FROM vw_margem_produto"):
            self.assertEqual(sit, "NA META" if margem >= 0.20 else "ABAIXO DA META", nome)
        self.assertEqual(self.um("SELECT COUNT(*) FROM vw_margem_produto"), 14)

    def test_limite_mei_do_ano(self):
        a, pct, proj, faixa = self.con.execute("SELECT acumulado, pct_limite, projecao, faixa FROM vw_limite_mei WHERE ano = 2026").fetchone()
        self.assertAlmostEqual(a, GAB["mei"]["acumulado_2026"], 2)
        self.assertAlmostEqual(pct, GAB["mei"]["pct_2026"], 5)
        self.assertAlmostEqual(proj, GAB["mei"]["projecao_2026_ritmo_do_ano"], 2)
        self.assertEqual(faixa, "VERDE")
        self.assertAlmostEqual(self.um("SELECT acumulado FROM vw_limite_mei WHERE ano = 2025"), GAB["mei"]["total_2025"], 2)

    def test_faixas_do_mei(self):
        """A faixa e a consequência para cada nível de faturamento (sugestão da comunidade no post do Projeto IV)."""
        casos = [(50000, "VERDE"), (60000, "AMARELO"), (75000, "LARANJA"), (81000, "LARANJA"), (90000, "VERMELHO"),
                 (97200, "VERMELHO"), (97300, "VERMELHO ESCURO")]
        for total, esperado in casos:
            con = criar_banco.criar(":memory:")
            con.execute("INSERT INTO Parametros VALUES ('taxa_transacao', 0.025, ''), ('limite_mei_anual', 81000, ''), ('margem_desejada', 0.2, '')")
            con.execute("INSERT INTO Produtos VALUES (1,'P01','x','y',10,20,60)")
            con.execute("INSERT INTO Vendas (pedido,id_produto,data_venda,quantidade,canal_venda,valor_total,forma_pagamento) "
                        "VALUES (1,1,'2027-12-31',1,'WhatsApp',?,'pix')", (total,))
            faixa, cons = con.execute("SELECT faixa, consequencia FROM vw_limite_mei").fetchone()
            self.assertEqual(faixa, esperado, total)
            if esperado == "VERMELHO":
                self.assertIn("até 20%", cons)
            if esperado == "VERMELHO ESCURO":
                self.assertIn("retroativo", cons)
            con.close()

    def test_notas_pendentes(self):
        self.assertEqual([r[0] for r in self.con.execute("SELECT pedido FROM vw_notas_pendentes ORDER BY pedido")],
                         GAB["notas_fiscais"]["pedidos_com_nota_pendente"])

    def test_estoque(self):
        self.assertEqual([r[0] for r in self.con.execute("SELECT codigo_material FROM vw_estoque_situacao WHERE situacao='REPOR'")],
                         GAB["estoque_abaixo_do_minimo"])

    def test_feedback_e_indicadores(self):
        i = GAB["indicadores"]
        antes, depois = self.con.execute("SELECT antes, depois FROM vw_feedback_antes_depois WHERE pergunta LIKE 'Horas por semana%'").fetchone()
        self.assertAlmostEqual(1 - depois / antes, i["reducao_tempo"], 5)
        self.assertGreaterEqual(1 - depois / antes, 0.30)                        # meta do relatório: redução de pelo menos 30%
        self.assertGreaterEqual(self.um("SELECT valor_numerico FROM Feedback WHERE pergunta LIKE 'Estou satisfeita%'"), 4)   # meta: nota >= 4


class TestRegistrarVenda(Base):
    def test_registra_e_aparece_no_painel(self):
        antes = self.um("SELECT COUNT(*) FROM Vendas")
        i, ped, total = registrar_venda.registrar(self.con, "P07", 2, "WhatsApp", "pix", "2026-09-18")
        self.assertEqual(total, 29.80)
        self.assertEqual(self.um("SELECT COUNT(*) FROM Vendas"), antes + 1)
        self.assertEqual(self.um("SELECT nota_fiscal FROM Vendas WHERE id_venda = ?", i), "não se aplica")
        self.assertEqual(self.um("SELECT pedidos FROM vw_faturamento_mensal WHERE ano_mes = '2026-09'"), GAB["mensal"]["2026-09"]["pedidos"] + 1)
        self.con.execute("DELETE FROM Vendas WHERE id_venda = ?", (i,))
        self.con.commit()

    def test_recusa_entradas_ruins(self):
        for args in [("P99", 1, "WhatsApp", "pix"), ("P07", 0, "WhatsApp", "pix"), ("P07", 1, "Telegram", "pix"), ("P07", 1, "WhatsApp", "boleto")]:
            with self.assertRaises(ValueError):
                registrar_venda.registrar(self.con, *args)
        with self.assertRaises(ValueError):                                        # PJ exige dizer da nota fiscal
            registrar_venda.registrar(self.con, "P07", 1, "WhatsApp", "pix", cliente="PJ")
        with self.assertRaises(ValueError):
            registrar_venda.registrar(self.con, "P07", 1, "WhatsApp", "pix", data="2026-13-40")
        self.assertEqual(self.um("SELECT COUNT(*) FROM Vendas"), GAB["contagens"]["vendas_linhas"])


class TestSaidas(Base):
    def test_exportacao_para_power_bi(self):
        saida = self.tmp / "exports"
        c = exportar_views_csv.exportar(self.con, saida)
        self.assertEqual(c["Vendas"], GAB["contagens"]["vendas_linhas"])
        self.assertEqual(c["Produtos"], 14)
        txt = (saida / "Vendas.csv").read_text(encoding="utf-8-sig")
        self.assertTrue(txt.startswith("id_venda;pedido;data_venda"))
        self.assertIn(",", txt.splitlines()[1])            # vírgula decimal

    def test_painel_html(self):
        html = gerar_dashboard.gerar_html(self.con, self.tmp / "painel.html").read_text(encoding="utf-8")
        for trecho in ("Dados fictícios", "Quanto eu faturo?", "De onde vêm as minhas vendas?", "Limite do MEI em 2026", "viewport"):
            self.assertIn(trecho, html)
        self.assertNotIn("__DADOS__", html)
        self.assertNotIn("http://", html.replace("http://www.w3.org", ""))     # funciona offline: sem links externos
        self.assertNotIn("https://", html)
        dados = json.loads(html.split("const D = ")[1].split(";\nconst brl")[0])
        self.assertEqual(len(dados["vendas"]), GAB["contagens"]["vendas_linhas"])
        self.assertAlmostEqual(sum(v[4] for v in dados["vendas"]), GAB["faturamento_total"], 2)

    def test_sem_dados_pessoais_nos_arquivos(self):
        import re
        for p in (RAIZ / "Dados_Ficticios" / "Planilhas_Origem").glob("*.csv"):
            txt = p.read_text(encoding="utf-8-sig")
            self.assertIsNone(re.search(r"@|\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|\(\d{2}\)\s?\d{4,5}-?\d{4}", txt), p.name)


if __name__ == "__main__":
    unittest.main(verbosity=1)
