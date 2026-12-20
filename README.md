# Lumen Photography – Examen Final Programación Web II

| | |
|---|---|
| **Alumno** | Luca Depetris |
| **Matrícula** | [MATRÍCULA] |
| **Carrera** | Tecnicatura en Programación de Sistemas |
| **Materia** | Programación Web II |

Sitio web para **Lumen Photography** (cliente ficticio) desarrollado con Python y Django.

## Enlaces
- Repositorio: https://github.com/LucaDepetris2/FInalWeb2LucaDepetris
- Sitio en Render: _(pendiente)_

## Instalación local
1. Crear y activar el entorno virtual:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
2. Instalar dependencias: `pip install -r requirements.txt`
3. Crear una base de datos PostgreSQL llamada `lumen_db`.
4. Copiar `.env.example` como `.env` y completar la contraseña de PostgreSQL.
5. Aplicar migraciones: `python manage.py migrate`
6. Iniciar el servidor: `python manage.py runserver`
