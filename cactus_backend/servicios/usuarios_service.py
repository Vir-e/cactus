from models.usuarios import Usuario
from repositorios.usuarios_repository import UsuariosRepository


class UsuariosService:
    def __init__(self):
        self.usuarios_repository = UsuariosRepository()

    def get_usuario_by_id_service(self, usuario_id: int):
        return self.usuarios_repository.get_usuario_by_id(usuario_id)

    def get_all_usuarios_service(self):
        return self.usuarios_repository.get_all_usuarios()

    def create_usuario_service(self, usuario: Usuario):
        return self.usuarios_repository.create_usuario(usuario)