from fastapi import APIRouter
from schemas.brinquedo import BrinquedoCreate, BrinquedoOut
from services.emprestimo_service import criar_brinquedo, listar_brinquedos

router = APIRouter(prefix="/brinquedos", tags=["Brinquedos"])

@router.post("", response_model=BrinquedoOut)
def post_brinquedo(data: BrinquedoCreate):
    return criar_brinquedo(data)

@router.get("", response_model=list[BrinquedoOut])
def get_brinquedos():
    return listar_brinquedos()
