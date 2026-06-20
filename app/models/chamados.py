from sqlalchemy import ForeignKey, String, Integer, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from app.models.usuarios import Base

class Chamados(Base):
    __tablename__ = "chamados"

    id: Mapped[int] = mapped_column(Integer(), primary_key = True, autoincrement=True)

    titulo: Mapped[str] = mapped_column(String(100), nullable=False )

    descricao: Mapped[str] = mapped_column(Text(), nullable=False)

    status: Mapped[str] = mapped_column(String(30),nullable=False, default ="Aberto")

    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)


    