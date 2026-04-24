from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class Emprestimo:

    id: int
    crianca_id: int
    brinquedo_id: int
    data_emprestimo: str
    data_devolucao_prevista: str
    data_devolucao_real: str = None
    status: str = "Emprestado"
    multa: float = 0.0
        
