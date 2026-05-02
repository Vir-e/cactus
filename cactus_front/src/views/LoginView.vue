<template>
    <div class="login-page">
      <!-- Componente Modal -->
      <LoginModal 
        @login-success="handleLoginSuccess"
      />
    </div>
  </template>
  
  <script setup>
  import { ref } from 'vue';
  import LoginModal from '../components/modals/LoginModal.vue';
  import { useRouter } from 'vue-router';
  
  const router = useRouter();
  const handleLoginSuccess = (data) => {
    //llamada al servicio de login
    console.log("Login success: ", data);
    router.push('/dashboard');
  };
  </script>
  
  <style scoped>
  .login-page {
    display: flex;
    flex-direction: column;
    align-items: center;
    padding-top: 100px;
  }
  </style>