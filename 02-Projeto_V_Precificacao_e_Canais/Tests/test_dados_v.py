"""Testes dos dados fictícios do Projeto V.  Uso: python Tests/test_dados_v.py"""
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "Src"))
import gerar_dados_v as V  # noqa: E402


class TestDadosV(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.g = V.gerar(42, cls.tmp.name)
        cls.sim = V.simular_v(42)

    def test_reprodutivel(self):
        with tempfile.TemporaryDirectory() as t2:
            g2 = V.gerar(42, t2)
        self.assertEqual(json.dumps(self.g, sort_keys=True), json.dumps(g2, sort_keys=True))

    def test_contagens_esperadas(self):
        c = self.g["contagens"]
        self.assertEqual((c["vendas_hist_linhas"], c["vendas_hist_pedidos"]), (252, 189))
        self.assertEqual((c["compras_hist"], c["despesas_hist"]), (80, 64))
        self.assertEqual((c["vendas_mon_linhas"], c["vendas_mon_pedidos"]), (20, 15))

    def test_datas_do_projeto(self):
        self.assertTrue(all(V.INICIO_V <= v["data"] <= V.FIM_HIST for v in self.sim["hist_vendas"]))
        self.assertTrue(all(V.MON_INI <= v["data"] <= V.MON_FIM for v in self.sim["mon_vendas"]))
        self.assertEqual((V.MON_FIM - V.MON_INI).days + 1, 15)
        self.assertEqual((V.FIM_HIST - V.ANTES_INI).days + 1, 15)
        self.assertEqual(V.FIM_HIST, date(2026, 4, 9))

    def test_trava_do_mei(self):
        m = self.g["mei"]
        self.assertLess(m["total_2025"], V.LIMITE_MEI)
        self.assertLess(max(m["por_mes"].values()), V.MEDIA_MENSAL_REF)
        self.assertLess(m["projecao_2026_ritmo_do_ano"], 0.9 * V.LIMITE_MEI)
        self.assertLess(m["projecao_2026_ritmo_dos_15_dias"], 0.9 * V.LIMITE_MEI)

    def test_trava_recusa_base_estourada(self):
        ruim = json.loads(json.dumps(self.g))
        ruim["mei"]["total_2025"] = 90000
        with self.assertRaises(SystemExit):
            V.trava_mei(ruim)

    def test_calculadora(self):
        P = V.PARAM
        for cod, c in self.g["calculadora"].items():
            self.assertAlmostEqual(c["custo_total"], c["material"] + c["mao_de_obra"] + c["fixos"] + c["embalagem"], places=3)
            self.assertGreaterEqual(c["preco_aplicado"], c["preco_atual"])               # nunca baixa o preço
            self.assertLessEqual(c["preco_aplicado"], max(c["preco_atual"], c["preco_sugerido"]) + 1e-9)
            self.assertLessEqual(c["preco_aplicado"], c["preco_atual"] * (1 + P["teto_reajuste"]) + 1e-9 if c["preco_sugerido"] > c["preco_atual"] else c["preco_atual"] + 1e-9)
            # margem no preço sugerido bate na meta (com folga de arredondamento para cima)
            m_sug = (c["preco_sugerido"] * (1 - P["taxa_transacao"]) - c["custo_total"]) / c["preco_sugerido"]
            self.assertGreaterEqual(m_sug, P["margem_desejada"] - 1e-9)
            if c["preco_sugerido"] <= c["preco_atual"]:
                self.assertEqual(c["preco_aplicado"], c["preco_atual"])
        self.assertEqual(self.g["calculadora_resumo"], {"produtos_ok_antes": 7, "produtos_a_reajustar": 7, "produtos_ok_depois": 8})

    def test_origem_fecha_com_o_total(self):
        o = self.g["origem"]
        self.assertAlmostEqual(sum(v["receita"] for v in o.values()), self.g["receita_monitoramento"], places=2)
        self.assertEqual(sum(v["pedidos"] for v in o.values()), self.g["contagens"]["vendas_mon_pedidos"])
        self.assertAlmostEqual(sum(v["pct_receita"] for v in o.values()), 1.0, places=4)
        self.assertTrue(all(v["pedidos"] >= 1 for v in o.values()))
        self.assertTrue(all(v["origem"] in V.CANAIS for v in self.sim["mon_vendas"]))
        self.assertTrue(all(v["origem"] == V.SEM_ORIGEM for v in self.sim["hist_vendas"]))

    def test_precos_do_monitoramento_sao_os_aplicados(self):
        for v in self.sim["mon_vendas"]:
            self.assertEqual(v["preco"], self.g["calculadora"][v["cod"]]["preco_aplicado"])
        for v in self.sim["hist_vendas"]:
            self.assertEqual(v["preco"], self.g["calculadora"][v["cod"]]["preco_atual"])

    def test_barbante_encareceu(self):
        self.assertEqual(self.g["materiais"]["M01"]["encarecendo"], "SIM")

    def test_arquivos_gerados(self):
        raiz = Path(self.tmp.name)
        for rel in ("Historico/vendas_out2025_a_abr2026.csv", "Monitoramento/vendas_15_dias.csv", "Monitoramento/tempo_por_canal.csv",
                    "Catalogo/catalogo_digital.csv", "Gabarito/esperado.json", "Gabarito/ESPERADO.md", "Referencia/parametros.csv"):
            self.assertTrue((raiz / rel).exists(), rel)
        linhas = (raiz / "Monitoramento" / "vendas_15_dias.csv").read_text(encoding="utf-8-sig").splitlines()
        self.assertEqual(len(linhas) - 1, 20)

    def test_sem_dados_pessoais_reais(self):
        txt = (Path(self.tmp.name) / "Catalogo" / "catalogo_digital.csv").read_text(encoding="utf-8-sig")
        import re
        self.assertNotIn("@", txt)                                   # nenhum e-mail
        self.assertIsNone(re.search(r"\d{4,5}-?\d{4}", txt))          # nenhum telefone
        self.assertIsNone(re.search(r"\d{3}\.\d{3}\.\d{3}-\d{2}", txt))   # nenhum CPF


if __name__ == "__main__":
    unittest.main(verbosity=1)
