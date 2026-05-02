import axios from 'axios';

// Creamos la instancia configurada
const apiClient = axios.create({
  baseURL: 'http://localhost:8000/api', // La URL de tu contenedor backend
  headers: {
    'Content-Type': 'application/json',
  },
});

// Este "Interceptor" es el truco profesional: 
// Se ejecuta ANTES de cada petición para añadir el token automáticamente.
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('auth_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default apiClient;