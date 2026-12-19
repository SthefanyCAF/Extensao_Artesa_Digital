"""Testes ESTRUTURAIS da planilha de referência (não calculam fórmulas; quem calcula é o Excel).
Na raiz do capítulo:  python -m unittest discover -s Tests -v
Precisam do pacote openpyxl; sem ele, os testes são ignorados."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "Src"))

try:
    from openpyxl import load_workbook
    import construir_planilha as C
except ImportError:      # openpyxl ausente
    load_workbook = None


@unittest.skipIf(load_workbook is None, "openpyxl não instalado")
class TestPlanilhaDeReferencia(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.pasta = Path(cls.tmp.name)
        cls.gab = json.loads((RAIZ / "Dados_Ficticios" / "Gabarito" / "esperado.json").read_text(encoding="utf-8"))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def abrir(self, versao):
        caminho = self.pasta / f"v{versao}.xlsx"
        if not caminho.exists():
            C.construir(versao, caminho)
        return load_workbook(caminho)

    def test_as_12_versoes_sao_geradas(self):
        for v in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12):
            wb = self.abrir(v)
            self.assertIn("Vendas", wb.sheetnames, f"versão {v}")

    def test_titulos_das_abas_batem_com_o_conferidor(self):
        wb = self.abrir(12)
        def linha(ws, n): return [c.value for c in ws[n]]
        self.assertEqual(linha(wb["Financas"], 1), ["Mês", "Receita bruta", "Recebido", "A receber",
                                                    "Compras de material", "Despesas", "Resultado de caixa"])
        self.assertEqual(linha(wb["Materiais"], 1)[:10], ["Código", "Material", "Unidade", "Estoque mínimo", "Custo médio",
                                                          "Comprado", "Consumido", "Estoque", "Situação", "Total gasto"])
        self.assertEqual(linha(wb["Produtos"], 1)[:10], ["Código", "Produto", "Categoria", "Preço de venda", "Tempo (min)",
                                                         "Custo de materiais", "Lucro unitário", "Margem",
                                                         "Unidades vendidas", "Lucro total"])
        self.assertEqual(linha(wb["Limite_MEI"], 7)[:5], ["Mês", "Receita bruta", "Acumulado", "% do limite", "Situação"])

    def test_limite_do_mei_e_81_mil(self):
        self.assertEqual(self.abrir(12)["Limite_MEI"]["B3"].value, 81000)

    def test_etapas_so_aparecem_na_versao_certa(self):
        self.assertNotIn("DePara_Produtos", self.abrir(1).sheetnames)
        self.assertIn("DePara_Produtos", self.abrir(2).sheetnames)
        self.assertNotIn("Caderno_Vendas", self.abrir(2).sheetnames)
        self.assertIn("Caderno_Vendas", self.abrir(3).sheetnames)
        self.assertNotIn("Analise", self.abrir(11).sheetnames)
        self.assertIn("Analise", self.abrir(12).sheetnames)

    def test_formulas_aparecem_passo_a_passo(self):
        self.assertIsNone(self.abrir(6)["Produtos"]["F2"].value)
        self.assertTrue(str(self.abrir(7)["Produtos"]["F2"].value).startswith("=SUMIF"))
        self.assertIsNone(self.abrir(7)["Financas"]["B2"].value)
        self.assertTrue(str(self.abrir(8)["Financas"]["B2"].value).startswith("=SUMIFS"))
        self.assertIsNone(self.abrir(8)["Limite_MEI"]["B3"].value)
        self.assertEqual(self.abrir(9)["Limite_MEI"]["B3"].value, 81000)

    def test_alerta_de_estoque_baixo_existe_a_partir_da_versao_6(self):
        self.assertEqual(len(self.abrir(5)["Materiais"].conditional_formatting), 0)
        self.assertEqual(len(self.abrir(6)["Materiais"].conditional_formatting), 1)

    def test_listas_e_protecao_so_a_partir_da_versao_10(self):
        v9, v10 = self.abrir(9), self.abrir(10)
        self.assertFalse(v9["Vendas"].protection.sheet)
        self.assertEqual(len(v9["Vendas"].data_validations.dataValidation), 0)
        self.assertTrue(v10["Vendas"].protection.sheet)
        self.assertEqual(len(v10["Vendas"].data_validations.dataValidation), 3)
        self.assertFalse(v10["Vendas"]["B2"].protection.locked)      # célula que ela preenche
        self.assertTrue(v10["Vendas"]["H2"].protection.locked)       # fórmula protegida

    def test_quantidade_de_linhas_migradas_e_de_setembro(self):
        def linhas(wb): return sum(1 for r in range(2, 1001) if wb["Vendas"][f"D{r}"].value not in (None, "") and not str(wb["Vendas"][f"D{r}"].value).startswith("="))
        self.assertEqual(linhas(self.abrir(10)), self.gab["caderno"]["linhas_vendas"])
        self.assertEqual(linhas(self.abrir(11)), self.gab["caderno"]["linhas_vendas"] + self.gab["acompanhamento"]["linhas_vendas"])

    def test_erros_de_digitacao_ficam_com_formula_ate_a_versao_3_e_codigo_na_4(self):
        for e in self.gab["caderno"]["erros_de_digitacao"]:
            celula = f"J{e['linha_no_arquivo']}"
            self.assertTrue(str(self.abrir(3)["Caderno_Vendas"][celula].value).startswith("="))
            self.assertEqual(self.abrir(4)["Caderno_Vendas"][celula].value, e["codigo_correto"])

    def test_fiado_de_setembro_atualiza_a_situacao(self):
        pedidos = {int(l.split(";")[0]) for l in (RAIZ / "Dados_Ficticios" / "Acompanhamento" /
                   "setembro_2025_recebimentos_fiado.csv").read_text(encoding="utf-8-sig").splitlines()[1:]}
        def situacoes(wb): return {wb["Vendas"][f"A{r}"].value: wb["Vendas"][f"J{r}"].value for r in range(2, 1001)
                                   if wb["Vendas"][f"A{r}"].value in pedidos}
        self.assertTrue(all(s == "pendente" for s in situacoes(self.abrir(10)).values()))
        self.assertTrue(all(s == "pago" for s in situacoes(self.abrir(11)).values()))
        self.assertEqual(len(pedidos), self.gab["acompanhamento"]["recebimentos_fiado"])


if __name__ == "__main__":
    unittest.main()
