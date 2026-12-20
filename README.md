# Lumen Photography – Examen Final Programación Web II

| | |
|---|---|
| **Alumno** | Luca Depetris |
| **Matrícula** | [MATRÍCULA] |
| **Carrera** | Tecnicatura en Programación de Sistemas |
| **Materia** | Programación Web II |
| **Profesora** | Analía Villegas |

Sitio web para **Lumen Photography**, el estudio del fotógrafo Tomás (cliente ficticio), desarrollado con
Python y Django. Incluye el sitio público, un formulario de contacto, un Panel de Administración
(Gestor de Consultas y Gestor de Contenidos), autenticación con validación por correo y APIs.

## Enlaces

- **Repositorio en GitHub:** https://github.com/LucaDepetris2/FInalWeb2LucaDepetris
- **Sitio en Render:** https://lumen-photography-1s60.onrender.com/
- **API externa consumida:** Sunrise-Sunset – https://api.sunrise-sunset.org/json
- **API propia:** https://lumen-photography-1s60.onrender.com/api/consultas/

## Tecnologías

- Python 3.14 y Django 5.2
- PostgreSQL (local y en Render)
- Django REST Framework (API propia)
- Bootstrap 5, CSS y JavaScript propios
- Requests (consumo de la API externa)
- WhiteNoise y Gunicorn (despliegue en Render)

## Estructura del proyecto

| Carpeta | Contenido |
|---|---|
| `lumen/` | Configuración del proyecto (`settings.py`, `urls.py`) y función para enviar correos (`correo.py`) |
| `sitio/` | Páginas públicas, formulario de contacto, modelos `Consulta` y `Servicio`, API propia |
| `panel/` | Panel de Administración: Dashboard (Gestor de Consultas) y CMS (Gestor de Contenidos) |
| `cuentas/` | Registro, validación por correo, inicio y cierre de sesión, recuperación de contraseña |
| `templates/` | Templates generales: `base.html`, includes (navbar, footer, mensajes, formularios) y correos |
| `static/` | Recursos generales del proyecto (CSS, JS y logo) |
| `<app>/static/<app>/` | Recursos propios de cada aplicación (fotos, estilos y scripts) |

## Funcionalidades y rutas

| Ruta | Descripción |
|---|---|
| `/` | Inicio: presentación, fotos destacadas y horarios de luz del día (API externa) |
| `/portfolio/` | Galería con filtro por categoría (retratos, eventos, moda y productos) |
| `/servicios/` | Servicios ofrecidos (contenido administrado desde el CMS) |
| `/sobre-mi/` | Trayectoria y forma de trabajar del fotógrafo |
| `/contacto/` | Formulario de consultas con validación en JavaScript y en Django, guardado en PostgreSQL y correo de confirmación |
| `/cuentas/registro/` | Registro (solo correos de la tabla de usuarios permitidos) |
| `/cuentas/validar/` | Validación de la cuenta con el código recibido por correo |
| `/cuentas/ingresar/` | Inicio de sesión con correo y contraseña, con opción "Olvidé mi contraseña" |
| `/panel/` | Dashboard – Gestor de Consultas: resumen estadístico y CRUD de consultas (requiere sesión) |
| `/panel/contenidos/` | CMS – Gestor de Contenidos de la página Servicios (requiere sesión) |
| `/api/consultas/` | API REST (Django REST Framework) que devuelve en JSON las consultas recibidas, sin autenticación |

### Clasificación automática de consultas

Al guardarse, cada consulta se clasifica según las palabras de su mensaje:

| Categoría | Palabras clave |
|---|---|
| Consulta Comercial | precio, costo, tarifa, compra |
| Consulta Técnica | soporte, error, problema, ayuda |
| Consulta de RRHH | trabajo, CV, empleo, linkedin |
| Consulta General | ninguna de las anteriores |

### Usuarios permitidos

La tabla `UsuarioPermitido` se carga automáticamente al ejecutar las migraciones con los correos:

- annavillegas@live.com.ar
- lucadepetris2@gmail.com

## Instalación local

1. Crear y activar el entorno virtual:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
2. Instalar las dependencias:
   ```
   pip install -r requirements.txt
   ```
3. Crear en PostgreSQL una base de datos llamada `lumen_db`.
4. Copiar `.env.example` como `.env` y completar la contraseña de PostgreSQL en `DATABASE_URL`.
5. Aplicar las migraciones (crean las tablas y cargan los usuarios permitidos y los servicios iniciales):
   ```
   python manage.py migrate
   ```
6. Iniciar el servidor:
   ```
   python manage.py runserver
   ```
7. Abrir http://127.0.0.1:8000/

## Despliegue en Render

- **Base de datos:** PostgreSQL de Render.
- **Build Command:** `bash build.sh` (instala dependencias, ejecuta `collectstatic` y `migrate`).
- **Start Command:** `gunicorn lumen.wsgi`
- **Variables de entorno:** `DATABASE_URL`, `SECRET_KEY`, `DEBUG=False`, `EMAIL_HOST`, `EMAIL_PORT`,
  `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`.

> Por limitaciones de Render, el envío de correos electrónicos se evalúa de manera local.
