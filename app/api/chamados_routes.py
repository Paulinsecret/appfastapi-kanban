from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import SessionLocal
from app import crud
from pydantic import BaseModel
from app.models import chamados
# --- ADICIONE ESTE BLOCO AQUI ---
# Esse "Schema" define quais dados a API espera receber da tela
class ChamadoCreate(BaseModel):
    titulo: str
    descricao: str
# --------------------------------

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

# Rota para CRIAR um novo chamado
@router.post("/")
def criar_novo_chamado(dados: ChamadoCreate, db: Session = Depends(get_db)):
    # Chamamos a função 'criar_chamado' que você fez no seu crud.py
    novo_cartao = crud.criar_chamado(
        db=db, 
        titulo=dados.titulo, 
        descricao=dados.descricao
    )
    # Retorna o cartão criado com o ID gerado pelo banco
    return novo_cartao

# Rota para ATUALIZAR o status de um chamado (Arrastar no Kanban)
@router.patch("/{chamado_id}/status")
def atualizar_status_do_chamado(chamado_id: int, novo_status: str, db: Session = Depends(get_db)):
    # Chamamos a função 'atualizar_status_processo' do seu crud.py
    chamado_atualizado = crud.atualizar_status_processo(
        db=db, 
        novo_status=novo_status, 
        chamado_id=chamado_id
    )
    return chamado_atualizado

@router.delete("/{chamado_id}/delete")
def deletar_chamado(chamado_id: int, db: Session = Depends(get_db)):

    chamado_alvo = db.query(chamados.Chamados).filter(chamados.Chamados.id == chamado_id).first()

    if not chamado_alvo:
        return {"erro": "Esse chamado nem existe no banco de dados!"}

    db.delete(chamado_alvo)

    db.commit()

    return {"status": "sucesso", "mensagem": f"Chamado {chamado_id} deletado!"}