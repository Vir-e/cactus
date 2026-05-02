# Hay 3 proyectos:
    -   cactus_backend
    -   cactus_frontend
    -   cactus_db

# Backend y frontend tienen sus respectivos Dockerfile para crear las imagenes. Db usa directamente una imagen de postgres. Con el docker-compose se levantan todos los servicios.

# La imagen del backend sera necesario recompilarla siempre que se instalen nuevas dependencias.El codigo está compartido en un volumen.


# COMANDOS DOCKER COMPOSE PARA LOS SERVICIOS

Levantar el entorno: docker compose up -d

Detenerlo: docker compose down

Reconstruir el backend tras cambios: docker compose up --build

