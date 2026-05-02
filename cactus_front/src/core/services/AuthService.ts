import { ref } from 'vue';
import UsuariosRepository from '../../infrastructure/repositories/usuariosRepository';


export class AuthService {
  // Creamos un estado reactivo
  public isAuthenticated = ref(!!localStorage.getItem('auth_token'));
  public user = ref(JSON.parse(localStorage.getItem('user_data') || 'null'));

  private usuariosRepository: UsuariosRepository;

  constructor() {
    this.usuariosRepository = new UsuariosRepository();
  }

  async login(credentials: { username: string; password: string }) {
    const data = await this.usuariosRepository.login(credentials);
    
    localStorage.setItem('auth_token', data.access_token);
    localStorage.setItem('user_data', JSON.stringify(data.user));
    
    // Actualizamos el estado reactivo
    this.isAuthenticated.value = true;
    this.user.value = data.user;
    
    return data.user;
  }

}