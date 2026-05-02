import apiClient from '../api/apiClient';

class UsuariosRepository {
    private apiUrl: string;

    constructor() {
        this.apiUrl = import.meta.env.VITE_API_URL;
        console.log("apiUrl: ", this.apiUrl);
    }

    async getUsuarios() {
        const response = await apiClient.get('/usuarios');
        return response.data;
    }

    async login(credentials: { username: string; password: string }) {
        const response = await apiClient.post('/auth/login', credentials);
        return response.data;
    }
}

export default UsuariosRepository;