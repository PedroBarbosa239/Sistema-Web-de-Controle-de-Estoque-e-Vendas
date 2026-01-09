from pydantic import BaseModel
from typing import Optional, List

class ProdutoBase(BaseModel):
    nome: str
    descricao: str | None = None
    preco: float
    estoque: int

class ProdutoCreate(ProdutoBase):
    pass

class ProdutoUpdate(ProdutoBase):
    pass

class ProdutoResponse(ProdutoBase):
    id: int

    class Config:
        from_attributes = True

class ProdutoUpdate(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    preco: Optional[float] = None
    estoque: Optional[int] = None

class ProdutoPaginadoResponse(BaseModel):
    items: List[ProdutoResponse]
    page: int
    limit: int
    total: int
    pages: int
