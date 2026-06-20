from app.config.database import SessionLocal, create_db_and_tables
from app.models.usuarios import Usuario
from app.api import chamados_routes
from fastapi import FastAPI

app = FastAPI(title="Kanban API")

app.include_router(chamados_routes.router)

@app.on_event("startup")

def main():
    print("🚀 1. Conectando e criando tabelas na nuvem (Neon/Postgres)...")
    create_db_and_tables()
    print("✅ Tabelas verificadas/criadas com sucesso!")

    print("\n👥 2. Verificando carga inicial de usuários (Seeding)...")
    session = SessionLocal()
    
    try:
        # Verifica se o usuário padrão já existe para não duplicar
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
            print("🎉 Usuário Fantasma ('Admin Padrão') salvo com sucesso no ID 1!")
        else:
            print(f"✅ O banco já possui usuários. Usuário atual: {usuario_existente.nome} (ID: {usuario_existente.id})")

    except Exception as e:
        session.rollback()
        print(f"❌ Erro ao inicializar o banco: {e}")
    finally:
        session.close()
        print("\n🔒 Conexão com o banco fechada de forma segura.")

if __name__ == "__main__":
    main()