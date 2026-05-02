import UsuariosRepository from '../../infrastructure/repositories/usuariosRepository';

class UsuariosService {
    private usuariosRepository: UsuariosRepository;

    constructor() {
        this.usuariosRepository = new UsuariosRepository();
    }

    async getUsuarios() {
        return this.usuariosRepository.getUsuarios();
    }
}

export default UsuariosService;