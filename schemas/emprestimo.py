from pydantic import BaseModel
from typing import Optional

class EmprestimoCreate(BaseModel):
    id: int
    crianca_id: int
    brinquedo_id: int
    data_devolucao_prevista: str

class EmprestimoOut(BaseModel):
    id: int
    crianca_id: int
    brinquedo_id: int
    data_emprestimo: str
    data_devolucao_prevista: str
    data_devolucao_real: Optional[str]
    status: str
    multa: float