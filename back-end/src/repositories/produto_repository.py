from sqlalchemy.orm import Session
from src.models.produto import Produto

def get_all(db: Session):
    return db.query(Produto).all()

def get_by_id(db: Session, produto_id: int)-> Produto | None:
    return db.query(Produto).filter(Produto.id == produto_id).first()

def create(db: Session, produto: Produto):
    db.add(produto)
    db.commit()
    db.refresh(produto)
    return produto

def delete(db: Session, produto: Produto):
    db.delete(produto)
    db.commit()

def update(db, produto, dados: dict):
    for campo, valor in dados.items():
        setattr(produto, campo, valor)

    db.commit()
    db.refresh(produto)
    return produto

def get_paginated(db, skip: int, limit: int):
    return (
        db.query(Produto)
        .offset(skip)
        .limit(limit)
        .all()
    )
