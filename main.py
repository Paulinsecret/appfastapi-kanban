from app.config.database import SessionLocal, create_db_and_tables
from app.models.usuarios import Usuario
from app.crud import criar_chamado, atualizar_status_processo

def main():
    print("1. Conectando e criando tabelas na nuvem (Neon/Postgres)...")
    create_db_and_tables()
    print("Tabelas verificadas/criadas com sucesso!")

    print("\n2. Verificando carga inicial de usuários (Seeding)...")
    session = SessionLocal()
    
    try:
        usuario_existente = session.query(Usuario).first()

        if not usuario_existente:
            print("ℹ️ Nenhum usuário encontrado. Criando o Usuário Fantasma...")
            usuario_fantasma = Usuario(
                nome="Admin Padrão",
                email="admin@kanban.com",
                senha_hash="admin"
            )
            session.add(usuario_fantasma)
            session.commit()
            print("Usuário Fantasma ('Admin Padrão') salvo com sucesso no ID 1!")
        else:
            print(f"✅ O banco já possui usuários. Usuário atual: {usuario_existente.nome} (ID: {usuario_existente.id})")

        print("\n3. Iniciando testes das engrenagens do Kanban...")
        

        chamado_teste = criar_chamado(session, titulo="Testando o Kanban", descricao="Minhas engrenagens funcionam")
        print(f"Chamado Criado! ID: {chamado_teste.id} | Status: {chamado_teste.status}")
        
        # PASSO B: Atualiza o status do chamado que acabou de ser criado
        chamado_atualizado = atualizar_status_processo(session, chamado_id=chamado_teste.id, novo_status="Em processo")
        print(f"🟢 Chamado Atualizado! ID: {chamado_atualizado.id} | Novo Status: {chamado_atualizado.status}")

    except Exception as e:
        session.rollback()
        print(f" Erro durante a execução: {e}")
    finally:
        session.close()
        print("\nConexão com o banco fechada.")

if __name__ == "__main__":
    main()