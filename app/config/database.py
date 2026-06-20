from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.usuarios import Base, Usuario
from app.models.chamados import Chamados

sqlite_url = "postgresql+psycopg2://neondb_owner:npg_sxJX84uCaYdg@ep-proud-boat-ac6p8omo.sa-east-1.aws.neon.tech/neondb?sslmode=require"

engine = create_engine(sqlite_url, echo=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

def create_db_and_tables():
    Base.metadata.create_all(engine)
