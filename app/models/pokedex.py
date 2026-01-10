from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.base import Base


class Pokedex(Base):
    __tablename__ = "pokedex"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    tipo = Column(String)
    habilidades = Column(String)
    imagens = Column(String)
    som = Column(String)
