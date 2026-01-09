from fastapi import FastAPI

from src.controllers.auth import router as auth_router
from src.controllers.produtos import router as produtos_router
from src.controllers.vendas import router as vendas_router
from src.repositories.database import Base, engine
from src.models import produto

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Sistema de Estoque e Vendas")


app.include_router(auth_router)
app.include_router(produtos_router)
app.include_router(vendas_router)

@app.get("/")
def root():
    return {"status": "API rodando"}
