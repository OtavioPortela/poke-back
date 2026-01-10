from sqlalchemy.orm import Session
from app.models.pokemons import Pokemons


def get_pokemon_by_name(db: Session, nome: str):
    return db.query(Pokemons).filter(Pokemons.nome == nome).first()


def list_pokemons(db: Session):
    return db.query(Pokemons).all()

def get_pokemon_by_id(db: Session, id: int):
    return db.query(Pokemons).filter(Pokemons.id == id).first()

def delete_pokemon(db: Session, id: int):
    db.query(Pokemons).filter(Pokemons.id == id).delete()
    db.commit()
