<template>
  <!-- Contenedor principal que ocupa toda la pantalla pero no centra -->
  <div class="app-container">
    
    <!-- Header pegado arriba (sticky-top) -->
    <header class="navbar navbar-expand-lg navbar-dark bg-dark shadow-sm sticky-top">
      <div class="container-fluid">
        <router-link to="/" class="navbar-brand d-flex align-items-center">
          <!-- Logo -->
          <img 
            src="@/assets/cactus_logo.png" 
            alt="Logo" 
            width="80" 
            height="80" 
            class="me-2"
          >
          <span class="fw-bold">CACTUS</span>
        </router-link>
      </div>
    </header>

    <!-- Contenido de las páginas -->
    <main class="container-fluid mt-4">
      <router-view />
    </main>

  </div>
</template>

<script setup>
</script>

<style>
/* Eliminamos cualquier centrado que pueda venir de otros archivos */
#app {
  max-width: 100% !important;
  margin: 0 !important;
  padding: 0 !important;
  display: block !important; /* Forzamos que no sea flex/grid centrado */
}

body {
  margin: 0;
  padding: 0;
  background-color: #f4f7f6;
}
</style>