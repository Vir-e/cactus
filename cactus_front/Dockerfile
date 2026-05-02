# Usamos una imagen de Node estable
FROM node:20.19-alpine3.22

# Establecemos el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiamos solo los archivos de dependencias para aprovechar la caché de capas de Docker
COPY package*.json ./

# Instalamos las dependencias
RUN npm install --no-audit --no-fund

# Copiamos el resto del código del proyecto
COPY . .

# Exponemos el puerto por defecto de Vite
EXPOSE 5173

# Comando para arrancar el servidor de desarrollo.
# Es vital el flag --host para que Vite escuche en todas las interfaces de red del contenedor.
CMD ["npm", "run", "dev", "--", "--host"]