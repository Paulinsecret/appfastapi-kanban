from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.usuarios import Base, Usuario
from app.models.chamados import Chamados

sqlite_url = "sqlite:///database.db"

engine = create_engine(sqlite_url, echo=True)

def create_db_and_tables():
    Base.metadata.create_all(engine)