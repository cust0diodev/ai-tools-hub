import sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from hub import Tool, Central, delegation_plan
class T(unittest.TestCase):
    def test_placar(self):
        c = Central([Tool("a"), Tool("b", stale=True), Tool("c", healthy=False)])
        self.assertEqual(c.scoreboard(), {"ok":1,"atencao":1,"erro":1})
    def test_escrita_aguarda_aprovacao(self):
        plan = delegation_plan(["ler metricas", "enviar relatorio"])
        self.assertEqual(plan[0]["mode"], "automatico")
        self.assertEqual(plan[1]["mode"], "aguardar_aprovacao")
if __name__ == "__main__": unittest.main()
