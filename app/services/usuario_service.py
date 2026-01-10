from sqlalchemy.orm import Session
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate
import bcrypt

def criar_usuario(db: Session, usuario: UsuarioCreate):
    # Gera salt e hash da senha
    salt = bcrypt.gensalt()
    senha_hash = bcrypt.hashpw(usuario.senha.encode('utf-8'), salt).decode('utf-8')

    db_usuario = Usuario(
        nome=usuario.nome,
        email=usuario.email,
        senha_hash=senha_hash
    )
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario
