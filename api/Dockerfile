# Imagen base: Python versión 3.12 sobre sistema ligero
FROM python:3.12-slim

LABEL descripcion="API Flask que entrega el catálogo de documentos"

# Establece la carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copia el archivo de dependencias primero (mejora rendimiento de caché)
COPY requirements.txt .

# Instala las librerías de Python sin mostrar mensajes detallados
RUN pip install --no-cache-dir -r requirements.txt

# Copia el resto del código de la aplicación
COPY . .

# Expone el puerto donde escucha la API
EXPOSE 5000

# Comando para iniciar la aplicación Flask
CMD ["python", "app.py"]
