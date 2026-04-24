from fastapi import APIRouter
from schemas.emprestimo import EmprestimoCreate, EmprestimoOut
from services.emprestimo_service import criar_emprestimo, listar_emprestimos, devolver_brinquedo

router = APIRouter(prefix="/emprestimos", tags=["Emprestimos"])

@router.post("", response_model=EmprestimoOut)
def post_emprestimo(data: EmprestimoCreate):
    return criar_emprestimo(data)

@router.get("", response_model=list[EmprestimoOut])
def get_emprestimos():
    return listar_emprestimos()

@router.get("/{id}", response_model=EmprestimoOut)
def get_emprestimo(id: int):
    resultado = listar_emprestimos(id)
    return resultado[0] if resultado else None

@router.put("/{id}/devolver", response_model=EmprestimoOut)
def put_devolver_brinquedo(id: int):
    return devolver_brinquedo(id)