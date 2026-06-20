from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import SessionLocal
from app import crud

# 1. Criamos o roteador da API
router = APIRouter(prefix="/chamados", tags=["Chamados"])

# 2. Função para abrir e fechar a conexão com o banco de dados a cada pedido
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 3. A rota que vai listar os chamados na tela do Kanban
@router.get("/")
def listar_todos_os_chamados(db: Session = Depends(get_db)):
    # Ela simplesmente chama a função que você criou no seu crud.py!
    lista_de_cartoes = crud.listar_chamados(db)
    return lista_de_cartoes