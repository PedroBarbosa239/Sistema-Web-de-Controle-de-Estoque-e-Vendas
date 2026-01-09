from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi import Query

from src.core.security import get_current_user
from src.schemas.produto import ProdutoCreate, ProdutoResponse, ProdutoUpdate,ProdutoPaginadoResponse
from src.services.produtos_service import produtos_service
from src.repositories.deps import get_db

router = APIRouter(prefix="/produtos", tags=["Produtos"])

@router.get(
    "/paginado",
    response_model=ProdutoPaginadoResponse
)
def listar_produtos_paginado(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return produtos_service.listar_paginado(
        db=db,
        page=page,
        limit=limit
    )
    


@router.get("/", response_model=list[ProdutoResponse])
def listar_produtos(
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return produtos_service.listar_produtos(db)

@router.get("/{produto_id}", response_model=ProdutoResponse | None)
def buscar_produto(
    produto_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return produtos_service.buscar_por_id(db, produto_id)


@router.put("/{produto_id}", response_model=ProdutoResponse)
def atualizar_produto(
    produto_id: int,
    dados: ProdutoUpdate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return produtos_service.atualizar_produto(db, produto_id, dados)


@router.post("/", response_model=ProdutoResponse)
def criar_produto(
    produto: ProdutoCreate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    try:
        return produtos_service.criar_produto(
        db=db,
        produto=produto
    )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@router.delete("/{produto_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_produto(
    produto_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    produtos_service.deletar_produto(db, produto_id)



