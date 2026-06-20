from sqlalchemy.orm import Session
from app.models.chamados import Chamados

# Função especialista em criar um chamado no banco
def criar_chamado(db: Session, titulo: str, descricao: str):
    
    # 1. Instanciamos o modelo Chamados.
    # É aqui que a mágica do "Usuário Fantasma" acontece: fixamos o usuario_id=1
    # e definimos que todo chamado novo nasce na coluna "A Fazer".
    novo_chamado = Chamados(
        titulo=titulo,
        descricao=descricao,
        status="A Fazer",
        usuario_id=1  # Vinculado diretamente ao Admin Padrão que criamos na main
    )
    
    # 2. Colocamos o objeto na fila de espera da sessão
    db.add(novo_chamado)
    
    # 3. Mandamos o comando definitivo (INSERT) para a nuvem da AWS/Neon
    db.commit()
    
    # 4. Atualizamos o nosso objeto Python com as informações que o banco gerou
    # (como o ID automático do chamado e a data de criação)
    db.refresh(novo_chamado)
    
    # 5. Devolvemos o chamado prontinho para quem chamou a função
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
