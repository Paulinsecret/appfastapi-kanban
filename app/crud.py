from sqlalchemy.orm import Session
from app.models.chamados import Chamados
from app.models.usuarios import Usuario # Adicione essa importação no topo do crud.py se não tiver

def criar_chamado(db: Session, titulo: str, descricao: str):
    
    # BUSCA INTELIGENTE: Pega o primeiro usuário que existir no banco
    usuario_padrao = db.query(Usuario).first()
    
    # Se por um milagre não houver usuário nenhum, usamos o ID 1 como plano B
    id_dono = usuario_padrao.id if usuario_padrao else 1

    novo_chamado = Chamados(
        titulo=titulo,
        descricao=descricao,
        status="A Fazer",
        usuario_id=id_dono  # <-- Agora usamos o ID real que achamos no banco!
    )
    
    db.add(novo_chamado)
    db.commit()
    db.refresh(novo_chamado)
    
    return novo_chamado
def atualizar_status_processo(db: Session, novo_status: str, chamado_id: str):
    id = chamado_id
    condicao_chamado_processo = db.query(Chamados).filter_by(id= chamado_id ).first()

    if condicao_chamado_processo:

        condicao_chamado_processo.status = novo_status

        db.commit()
        db.refresh(condicao_chamado_processo)
    
    return condicao_chamado_processo


def listar_chamados(db: Session):

    todos_chamados = db.query(Chamados).all()

    return todos_chamados


def buscar_chamado_id(db: Session, chamado_id: int):


    filtro_pesquisa = db.query(Chamados).filter_by(id = chamado_id).first()

    return filtro_pesquisa
