"""Registro de ferramentas, health checks e delegação com aprovação."""
from dataclasses import dataclass

@dataclass
class Tool:
    name: str; healthy: bool = True; stale: bool = False
    @property
    def status(self):
        if not self.healthy: return "erro"
        return "atencao" if self.stale else "ok"

class Central:
    def __init__(self, tools): self.tools = tools
    def scoreboard(self):
        counts = {"ok":0,"atencao":0,"erro":0}
        for t in self.tools: counts[t.status] += 1
        return counts

def delegation_plan(steps):
    """Passos de leitura rodam; passos de escrita aguardam aprovacao."""
    return [{"step": s, "mode": "automatico" if s.startswith("ler") else "aguardar_aprovacao"} for s in steps]
