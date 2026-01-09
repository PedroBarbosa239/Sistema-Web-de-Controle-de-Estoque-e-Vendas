from fastapi import APIRouter

router = APIRouter(
    prefix="/vendas",
    tags=["Vendas"]
)

@router.get("/")
def listar_vendas():
    return []
