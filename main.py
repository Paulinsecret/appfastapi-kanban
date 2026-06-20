from app.config.database import SessionLocal, create_db_and_tables
from app.models.usuarios import Usuario
from app.api import chamados_routes
# pyrefly: ignore [missing-import]
from fastapi import FastAPI
# pyrefly: ignore [missing-import]
from fastapi.middleware.cors import CORSMiddleware
# 💡 IMPORTANTE: Adicionamos o FileResponse aqui no topo para o Python não dar erro!
from fastapi.responses import FileResponse 

app = FastAPI(title="Kanban API")

# 🚨 CONFIGURAÇÃO DO CORS (Libera a conversa entre o Front-end e o Back-end)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Autoriza qualquer página (incluindo seu index.html local)
    allow_credentials=True,
    allow_methods=["*"],      # Autoriza GET, POST, PATCH, OPTIONS, etc.
    allow_headers=["*"],      # Autoriza todos os cabeçalhos de requisição
)

# Inclui as rotas DEPOIS de configurar o CORS
app.include_router(chamados_routes.router)

@app.on_event("startup")
def startup_event():
    print("🚀 1. Conectando e criando tabelas na nuvem (Neon/Postgres)...")
    create_db_and_tables()

    print("\n👥 2. Verificando carga inicial de usuários (Seeding)...")
    db = SessionLocal()
    try:
        admin_existe = db.query(Usuario).filter_by(id=1).first()
        if not admin_existe:
            admin = Usuario(
                nome="Admin Padrão",
                email="admin@kanban.com",
                senha_hash="scrypt:32768:8:1$pGv1...", 
                is_admin=True
            )
            db.add(admin)
            db.commit()
            print("🌱 Usuário 'Admin Padrão' criado com sucesso!")
        else:
            print(f"✅ O banco já possui usuários. Usuário atual: {admin_existe.nome} (ID: {admin_existe.id})")
    finally:
        db.close()
        print("\n🔒 Conexão com o banco fechada de forma segura.")

# 🌐 Rota que serve o seu HTML visual direto na página inicial!
@app.get("/")
async def read_index():
    return FileResponse("index.html")