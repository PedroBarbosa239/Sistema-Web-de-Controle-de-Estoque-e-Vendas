from sqlalchemy.orm import Session
from fastapi import HTTPException
from math import ceil

from src.models.produto import Produto
from src.schemas.produto import ProdutoCreate, ProdutoUpdate
from src.repositories import produto_repository


class ProdutoService:
    def __init__(self):
        self.produtos = []
    
    def listar_produtos(self, db: Session):
        return db.query(Produto).all()
    
    def criar_produto(self, db: Session, produto: ProdutoCreate):
        if produto.preco <= 0:
            raise HTTPException(status_code=400, detail="Preço inválido")

        if produto.estoque < 0:
            raise HTTPException(status_code=400, detail="Estoque inválido")

        novo_produto = Produto(
            nome=produto.nome,
            descricao=produto.descricao,
            preco=produto.preco,
            estoque=produto.estoque
        )

        return produto_repository.create(db, novo_produto)
    
    def buscar_por_id(self, db: Session, produto_id: int) -> Produto | None:
        return produto_repository.get_by_id(db, produto_id)
    
    def atualizar_produto(self, db: Session, produto_id: int, dados: ProdutoUpdate):
        produto = produto_repository.get_by_id(db, produto_id)

        if not produto:
            raise HTTPException(status_code=404, detail="Produto não encontrado")

        if dados.preco is not None and dados.preco <= 0:
            raise HTTPException(status_code=400, detail="Preço inválido")

        if dados.estoque is not None and dados.estoque < 0:
            raise HTTPException(status_code=400, detail="Estoque inválido")

        return produto_repository.update(
            db,
            produto,
            dados.model_dump(exclude_unset=True)
        )
    
    def deletar_produto(self, db: Session, produto_id: int):
        produto = produto_repository.get_by_id(db, produto_id)

        if not produto:
            raise HTTPException(status_code=404, detail="Produto não encontrado")

        # regra de delete de produto
        if produto.estoque > 0:
            raise HTTPException(
                status_code=400,
                detail="Não é possível deletar produto com estoque"
            )

        produto_repository.delete(db, produto)
        return None
    
    def listar_paginado(self, db: Session, page: int, limit: int):
        offset = (page - 1) * limit

        total = db.query(Produto).count()

        items = (
            db.query(Produto)
            .offset(offset)
            .limit(limit)
            .all()
        )

        pages = ceil(total / limit) if total > 0 else 1

        return {
            "items": items,
            "page": page,
            "limit": limit,
            "total": total,
            "pages": pages,
        }

produtos_service = ProdutoService()