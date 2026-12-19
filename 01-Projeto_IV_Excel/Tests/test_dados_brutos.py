"""Testes dos dados fictícios. Na raiz do projeto:  python -m unittest discover -s Tests -v"""
import csv
import filecmp
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "Src"))
import gerar_dados_brutos as G  # noqa: E402


def ler(caminho):
    with open(caminho, newline="", encoding="utf-8-sig") as f:
        return list(csv.reader(f, delimiter=";"))


def numero(txt):
    """'R$ 89,90' -> 89.9 | '89,9' -> 89.9"""
    return float(txt.replace("R$", "").strip().replace(",", "."))


class TestDadosBrutos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.pasta = Path(cls.tmp.name)
        cls.g = G.gerar(42, cls.pasta)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    # ---------------------------------------------------------------- MEI
    def test_faturamento_do_ano_abaixo_do_limite_do_mei(self):
        total = self.g["etapas"]["acompanhamento"]["totais"]["receita_bruta"]
        self.assertLess(total, G.LIMITE_MEI_ANUAL)

    def test_nenhum_mes_acima_da_media_mensal_de_referencia(self):
        for mes, d in self.g["etapas"]["acompanhamento"]["meses"].items():
            self.assertLessEqual(d["receita_bruta"], G.MEDIA_MENSAL_REF, mes)

    def test_projecao_do_ano_com_folga_de_pelo_menos_30_por_cento(self):
        proj = self.g["etapas"]["acompanhamento"]["totais"]["projecao_anual"]
        self.assertLessEqual(proj, 0.70 * G.LIMITE_MEI_ANUAL)

    def test_trava_do_mei_recusa_base_que_estoura_o_limite(self):
        original = G.LIMITE_MEI_ANUAL
        try:
            G.LIMITE_MEI_ANUAL = 10000.00     # limite artificialmente baixo: a trava tem de disparar
            with tempfile.TemporaryDirectory() as t:
                with self.assertRaises(SystemExit):
                    G.gerar(42, t)
        finally:
            G.LIMITE_MEI_ANUAL = original

    def test_das_mei_2025_confere_com_o_salario_minimo(self):
        self.assertAlmostEqual(G.DAS_MEI_2025, 0.05 * 1518.00 + 1.00, places=2)

    # ---------------------------------------------------------------- reprodutibilidade
    def test_mesma_semente_gera_arquivos_identicos(self):
        with tempfile.TemporaryDirectory() as t2:
            G.gerar(42, t2)
            for arq in sorted(self.pasta.rglob("*.*")):
                outro = Path(t2) / arq.relative_to(self.pasta)
                self.assertTrue(filecmp.cmp(arq, outro, shallow=False), arq.name)

    def test_semente_diferente_gera_vendas_diferentes(self):
        with tempfile.TemporaryDirectory() as t2:
            G.gerar(7, t2)
            self.assertFalse(filecmp.cmp(self.pasta / "Raw" / "caderno_vendas_2025.csv",
                                         Path(t2) / "Raw" / "caderno_vendas_2025.csv", shallow=False))

    # ---------------------------------------------------------------- contagens e coerência
    def test_contagens_dos_arquivos_batem_com_o_gabarito(self):
        c = self.g["caderno"]
        self.assertEqual(len(ler(self.pasta / "Raw" / "caderno_vendas_2025.csv")) - 1, c["linhas_vendas"])
        self.assertEqual(len(ler(self.pasta / "Raw" / "caderno_compras_2025.csv")) - 1, c["linhas_compras"])
        self.assertEqual(len(ler(self.pasta / "Raw" / "caderno_despesas_2025.csv")) - 1, c["linhas_despesas"])
        a = self.g["acompanhamento"]
        self.assertEqual(len(ler(self.pasta / "Acompanhamento" / "setembro_2025_vendas.csv")) - 1, a["linhas_vendas"])
        self.assertEqual(len(ler(self.pasta / "Acompanhamento" / "setembro_2025_compras.csv")) - 1, a["linhas_compras"])

    def test_valores_do_caderno_somam_o_total_do_gabarito(self):
        linhas = ler(self.pasta / "Raw" / "caderno_vendas_2025.csv")[1:]
        soma = round(sum(numero(l[5]) for l in linhas), 2)
        self.assertAlmostEqual(soma, self.g["caderno"]["valor_total_das_linhas"], places=2)
        self.assertAlmostEqual(soma, self.g["etapas"]["migracao"]["totais"]["receita_bruta"], places=2)

    def test_tabelas_de_para_nao_tem_chaves_repetidas(self):
        for arq in ("de_para_produtos", "de_para_materiais", "de_para_despesas", "de_para_pagamento"):
            chaves = [l[0].strip().lower() for l in ler(self.pasta / "Referencia" / f"{arq}.csv")[1:]]
            self.assertEqual(len(chaves), len(set(chaves)), arq)

    def test_so_as_4_descricoes_com_erro_de_digitacao_ficam_sem_correspondencia(self):
        de_para = {l[0].strip().lower(): l[1] for l in ler(self.pasta / "Referencia" / "de_para_produtos.csv")[1:]}
        sem = [i + 2 for i, l in enumerate(ler(self.pasta / "Raw" / "caderno_vendas_2025.csv")[1:])
               if l[3].strip().lower() not in de_para]
        esperado = sorted(e["linha_no_arquivo"] for e in self.g["caderno"]["erros_de_digitacao"])
        self.assertEqual(sorted(sem), esperado)
        self.assertEqual(len(sem), 4)

    def test_compras_e_despesas_sempre_tem_correspondencia(self):
        mat = {l[0].strip().lower() for l in ler(self.pasta / "Referencia" / "de_para_materiais.csv")[1:]}
        desp = {l[0].strip().lower() for l in ler(self.pasta / "Referencia" / "de_para_despesas.csv")[1:]}
        for l in ler(self.pasta / "Raw" / "caderno_compras_2025.csv")[1:]:
            self.assertIn(l[1].strip().lower(), mat)
        for l in ler(self.pasta / "Raw" / "caderno_despesas_2025.csv")[1:]:
            self.assertIn(l[1].strip().lower(), desp)

    def test_formas_de_pagamento_do_caderno_tem_correspondencia(self):
        pag = {l[0].strip().lower() for l in ler(self.pasta / "Referencia" / "de_para_pagamento.csv")[1:]}
        for l in ler(self.pasta / "Raw" / "caderno_vendas_2025.csv")[1:]:
            self.assertIn(l[6].strip().lower(), pag)

    def test_estoque_nunca_negativo_em_nenhuma_etapa(self):
        for etapa in self.g["etapas"].values():
            for cod, m in etapa["materiais"].items():
                self.assertGreaterEqual(m["estoque"], -1e-9, cod)

    def test_todos_os_codigos_usados_existem_no_cadastro(self):
        prod = {l[0] for l in ler(self.pasta / "Referencia" / "produtos.csv")[1:]}
        mat = {l[0] for l in ler(self.pasta / "Referencia" / "materiais.csv")[1:]}
        for l in ler(self.pasta / "Referencia" / "ficha_tecnica.csv")[1:]:
            self.assertIn(l[0], prod); self.assertIn(l[1], mat)
        for l in ler(self.pasta / "Acompanhamento" / "setembro_2025_vendas.csv")[1:]:
            self.assertIn(l[2], prod)
        for l in ler(self.pasta / "Acompanhamento" / "setembro_2025_compras.csv")[1:]:
            self.assertIn(l[1], mat)

    def test_recebimentos_de_fiado_apontam_para_pedidos_do_caderno_em_aberto(self):
        em_aberto = {int(l[0]) for l in ler(self.pasta / "Raw" / "caderno_vendas_2025.csv")[1:]
                     if "aberto" in l[7].lower()}
        for l in ler(self.pasta / "Acompanhamento" / "setembro_2025_recebimentos_fiado.csv")[1:]:
            self.assertIn(int(l[0]), em_aberto)

    def test_gabarito_do_arquivo_e_igual_ao_gerado(self):
        gravado = json.loads((self.pasta / "Gabarito" / "esperado.json").read_text(encoding="utf-8"))
        self.assertEqual(gravado["etapas"]["migracao"]["totais"], self.g["etapas"]["migracao"]["totais"])

    @unittest.skipUnless(sys.version_info[:2] == (3, 12), "valores de referência calibrados no Python 3.12")
    def test_valores_de_referencia_semente_42(self):
        m, a = self.g["etapas"]["migracao"]["totais"], self.g["etapas"]["acompanhamento"]["totais"]
        self.assertEqual((m["linhas_de_venda"], m["pedidos"], m["entradas_de_material"], m["lancamentos_de_despesa"]),
                         (281, 217, 100, 71))
        self.assertAlmostEqual(m["receita_bruta"], 23068.80, places=2)
        self.assertAlmostEqual(a["receita_bruta"], 25458.10, places=2)


if __name__ == "__main__":
    unittest.main()
