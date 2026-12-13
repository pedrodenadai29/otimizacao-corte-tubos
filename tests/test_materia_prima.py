"""Regressão isolada da identidade da matéria-prima e do cálculo de sobras."""
import ast
import unittest
from pathlib import Path


def carregar_funcoes(entradas, pesos):
    source = Path(__file__).resolve().parents[1] / "Corte-de-Tubos.py"
    arvore = ast.parse(source.read_text(encoding="utf-8-sig"))
    nomes = {"validar_entrada_inteira", "capturar_cortes", "agrupar_cortes",
             "alocar_cortes_em_pacotes", "calcular_desperdicio_total"}
    funcoes = [n for n in arvore.body if isinstance(n, ast.FunctionDef) and n.name in nomes]
    assert len(funcoes) == len(nomes)
    iterator = iter(entradas)
    scope = {"materia_prima_pesos": pesos, "input": lambda prompt: next(iterator), "print": lambda *a: None}
    exec(compile(ast.Module(body=funcoes, type_ignores=[]), str(source), "exec"), scope)
    return scope


class TestMateriaPrima(unittest.TestCase):
    def test_codigos_distintos_com_pesos_iguais(self):
        pesos = {"MP-A": 0.1, "MP-B": 0.1}
        f = carregar_funcoes(["100", "1", "1", "100", "1", "2", ""], pesos)
        cortes = f["capturar_cortes"]([250])
        self.assertEqual(cortes, [(100, "MP-A"), (100, "MP-B")])
        tubos = f["alocar_cortes_em_pacotes"](f["agrupar_cortes"](cortes), [250])
        self.assertEqual(len(tubos), 2)
        self.assertEqual({t["materia_prima"] for t in tubos}, set(pesos))
        self.assertTrue(all(len(t["cortes"]) == 1 for t in tubos))
        sobras, massas = f["calcular_desperdicio_total"](tubos, pesos)
        self.assertEqual(sobras, {"MP-A": 150, "MP-B": 150})
        self.assertAlmostEqual(massas["MP-A"], 15)
        self.assertAlmostEqual(massas["MP-B"], 15)

    def test_materia_prima_nao_informada(self):
        f = carregar_funcoes(["100", "1", "", ""], {"MP-A": 0.1})
        cortes = f["capturar_cortes"]([250])
        self.assertEqual(cortes, [(100, "Não especificado")])
        tubos = f["alocar_cortes_em_pacotes"](f["agrupar_cortes"](cortes), [250])
        sobras, massas = f["calcular_desperdicio_total"](tubos, {"MP-A": 0.1})
        self.assertEqual(sobras, {"Não especificado": 150})
        self.assertEqual(massas, {"Não especificado": 0})


if __name__ == "__main__":
    unittest.main()
