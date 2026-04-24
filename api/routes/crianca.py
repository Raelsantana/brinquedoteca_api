from fastapi import APIRouter
from schemas.crianca import CriancaCreate, CriancaOut
from schemas.emprestimo import EmprestimoOut
from services.emprestimo_service import criar_crianca, listar_criancas, listar_emprestimos_por_crianca

router = APIRouter(prefix="/criancas", tags=["Criancas"])

@router.post("", response_model=CriancaOut)
def post_crianca(data: CriancaCreate):
    return criar_crianca(data)

@router.get("", response_model=list[CriancaOut])
def get_criancas():
    return listar_criancas()

@router.get("/{id}/emprestimos", response_model=list[EmprestimoOut])
def get_crianca_emprestimos(id: int):
    return listar_emprestimos_por_crianca(id)
