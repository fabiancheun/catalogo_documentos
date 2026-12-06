# Catálogo de Documentos

Proyecto desarrollado para la asignatura de DevOps. Implementa una aplicación web compuesta por un servicio frontend y una API de datos, ejecutándose en contenedores Docker y gestionada mediante Docker Compose.

## Estructura del Proyecto

- **frontend** - Servidor web Nginx que sirve la interfaz de usuario
- **api** - Servicio Flask que provee los datos del catálogo de documentos
- **.github/workflows** - Pipeline de integración continua con GitHub Actions

## Tecnologías Utilizadas

- Docker y Docker Compose
- Nginx
- Python / Flask
- GitHub Actions

## Cómo Ejecutar el Proyecto

1. Clonar o descargar este repositorio
2. Ejecutar `docker compose config` para validar la configuración
3. Ejecutar `docker compose up -d` para levantar los servicios
4. Acceder al frontend desde `http://localhost:8080`

## Pipeline de Integración Continua

Cada cambio en el código activa automáticamente una validación que verifica la configuración de Docker Compose y confirma que los endpoints del sistema estén correctamente declarados.
