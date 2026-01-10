from sqlalchemy.orm import Session
from app.models.usuario import Usuario

def get_usuario_by_id(db: Session, id: int):
    return db.query(Usuario).filter(Usuario.id == id).first()
