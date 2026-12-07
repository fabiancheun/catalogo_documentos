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

## Medidas de protección de información sensible

Para evitar que credenciales, contraseñas o datos privados queden expuestos en el repositorio público, se implementaron las siguientes prácticas:

- **Archivo `.env.example`:** Contiene únicamente los nombres de las variables de entorno, sin valores reales. Cada persona que utilice el proyecto debe crear su propio archivo `.env` con sus configuraciones locales.
- **Archivo `.gitignore`:** Especifica qué archivos y carpetas no deben incluirse en el control de versiones. Entre ellos, el archivo `.env` con información sensible.
- **No se incluyeron valores fijos en `compose.yaml`:** Las configuraciones que podrían contener datos privados se referencian mediante variables de entorno, evitando que queden escritas directamente en el archivo de configuración.

---

## Análisis de resultados

El desarrollo de este proyecto permitió aplicar de forma práctica los principios fundamentales de DevOps: infraestructura como código, integración continua y despliegue automatizado. Se logró construir una aplicación multicomponente que se ejecuta de forma aislada y reproducible en cualquier equipo que cuente con Docker.

Durante el proceso se identificaron y resolvieron distintos desafíos, entre ellos la configuración de las comprobaciones de salud adaptadas a cada imagen de contenedor y la configuración de acceso entre el navegador y el servicio de datos. Estos ajustes demostraron que el diagnóstico y la adaptación de la configuración son parte habitual y necesaria del ciclo de implementación.

---

## Propuestas de mejora

Como oportunidades de optimización para futuras implementaciones, se proponen las siguientes mejoras:

- **Ampliar las pruebas automatizadas:** Incorporar validaciones funcionales y de disponibilidad en el flujo de integración continua para detectar problemas de forma anticipada.
- **Análisis de seguridad:** Integrar herramientas que revisen vulnerabilidades en las imágenes de contenedores antes de desplegarlas.
- **Estrategias de despliegue:** Profundizar en estrategias de despliegue controlado que permitan actualizar los servicios sin interrumpir su disponibilidad.
- **Variables de entorno en producción:** Definir un esquema seguro para gestionar credenciales y configuraciones sensibles en entornos públicos.

---

## Comentario final

Este proyecto demostró que mediante herramientas estándar y buenas prácticas es posible gestionar el ciclo de vida completo de una aplicación de forma ordenada, segura y reproducible. La documentación, el versionado de la configuración y la protección de datos sensibles resultan tan importantes como el propio código del sistema, ya que son los elementos que permiten que el trabajo sea sostenible, colaborativo y mantenible a lo largo del tiempo.