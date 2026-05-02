from models.usuarios import Usuario
from engine_db import SessionLocal


class UsuariosRepository:
    def __init__(self):
        self.session = SessionLocal()

    def get_usuario_by_id(self, usuario_id: int):
        with SessionLocal() as db:
            return db.query(Usuario).filter(Usuario.id == usuario_id).first()

    def get_all_usuarios(self):
        with SessionLocal() as db:
            return db.query(Usuario).all()

    def create_usuario(self, usuario: Usuario):
        with SessionLocal() as db:
            db.add(usuario)
            db.commit()
            db.refresh(usuario)
            return usuario