<template>
  <!-- Fondo oscuro de la modal -->
  <div class="modal-backdrop fade show"></div>

  <!-- Estructura de la Modal de Bootstrap 5 -->
  <div class="modal d-block" tabindex="-1">
    <div class="modal-dialog modal-dialog-centered">
      <div class="modal-content shadow">
        
        <div class="modal-header bg-success text-white">
          <h5 class="modal-title">Acceso al Sistema</h5>
        </div>

        <div class="modal-body p-4">
          <form @submit.prevent="handleSubmit">
            
            <div class="mb-3">
              <label class="form-label font-weight-bold">Usuario</label>
              <input v-model="username" type="text" class="form-control" placeholder="Tu nombre de usuario" required>
            </div>

            <div class="mb-4">
              <label class="form-label">Contraseña</label>
              <input v-model="password" type="password" class="form-control" placeholder="••••••••" required>
            </div>

            <div class="d-grid gap-2">
              <button type="submit" class="btn btn-success">Entrar</button>
              <button type="button" class="btn btn-outline-secondary" @click="$emit('close')">Cancelar</button>
            </div>

          </form>
        </div>

      </div>
    </div>
  </div>
</template>
  
<script setup>
import { ref } from 'vue';
import UsuariosService from '../../core/services/usuariosService';
import {AuthService} from '../../core/services/AuthService';


const username = ref('');
const password = ref('');
const emit = defineEmits(['close', 'login-success']);

const handleSubmit = async () => {
  // Aquí iría la lógica de validación o llamada al backend
  console.log("Intentando login con:", username.value, password.value);
  const usuariosService = new UsuariosService();
  const usuarios = await usuariosService.getUsuarios();
  console.log(usuarios);
  const authService = new AuthService();
  const auth = await authService.login({username: username.value, password: password.value});
  console.log("---------------auth: ", auth);
  emit('login-success', { user: username.value });
};
</script>
  
<style scoped>
/* Solo necesitamos este pequeño ajuste para que se vea sobre el fondo */
.modal-backdrop {
  z-index: 1040;
}
.modal {
  z-index: 1050;
}
</style>