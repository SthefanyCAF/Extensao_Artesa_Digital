"""Testes da planilha do Projeto V (precisa de openpyxl; o recálculo precisa do LibreOffice e é opcional).
Uso: python Tests/test_construir_planilha_v.py"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "Src"))
try:
    from openpyxl import load_workbook
    import construir_planilha_v as C
except ImportError:
    C = None


@unittest.skipIf(C is None, "openpyxl não instalado")
class TestPlanilhaV(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.arq = {}
        for v in range(1, 12):
            cls.arq[v] = Path(C.construir(v, Path(cls.tmp.name) / f"v{v}.xlsx"))

    def test_abas_crescem_a_cada_versao(self):
        n = [len(load_workbook(self.arq[v]).sheetnames) for v in range(1, 12)]
        self.assertEqual(n, sorted(n))
        self.assertEqual(n[-1], 16)

    def test_formulas_da_calculadora(self):
        ws = load_workbook(self.arq[11])["Calculadora"]
        self.assertIn("ROUNDUP", ws["K2"].value)
        self.assertIn("ROUNDDOWN", ws["L2"].value)
        self.assertEqual(ws["O2"].value.count("REAJUSTAR"), 1)

    def test_lista_suspensa_e_protecao(self):
        wb = load_workbook(self.arq[11])
        self.assertEqual(len(wb["Simulador"].data_validations.dataValidation), 1)
        self.assertTrue(wb["Calculadora"].protection.sheet)
        self.assertIsNone(wb["Calculadora"].protection.password)       # sem senha

    def test_grafico(self):
        self.assertEqual(len(load_workbook(self.arq[11])["Origem_Vendas"]._charts), 1)

    @unittest.skipUnless(shutil.which("soffice") or shutil.which("libreoffice"), "LibreOffice não encontrado")
    def test_recalculo_sem_erro_e_confere_com_gabarito(self):
        script = Path("/mnt/skills/public/xlsx/scripts/recalc.py")
        if not script.exists():
            self.skipTest("script de recálculo indisponível")
        copia = Path(self.tmp.name) / "final.xlsx"
        shutil.copy(self.arq[11], copia)
        r = subprocess.run([sys.executable, str(script), str(copia), "120"], capture_output=True, text=True)
        self.assertIn('"total_errors": 0', r.stdout)
        r = subprocess.run([sys.executable, str(RAIZ / "Tests" / "conferir_planilha.py"), str(copia)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=1)
