# Imagen base: Nginx versión ligera sobre Alpine Linux
FROM nginx:alpine

# Etiqueta de referencia
LABEL descripcion="Servidor Nginx para el frontend del catálogo de documentos"

# Copia el archivo de la página web al lugar donde Nginx busca los archivos
COPY index.html /usr/share/nginx/html/index.html

# Expone el puerto interno donde escucha Nginx
EXPOSE 80

# Comando por defecto al iniciar el contenedor (Nginx en primer plano)
CMD ["nginx", "-g", "daemon off;"]
