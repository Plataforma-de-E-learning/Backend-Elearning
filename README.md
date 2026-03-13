# 📚 E-Learning Platform – Backend

API backend para la plataforma de E-learning, construida con **FastAPI**, **SQLAlchemy async** y **SQLite**.

## 🚀 ¿Qué hace este backend?

- Gestiona usuarios, autenticación JWT y protección de rutas.
- Expone endpoints para cursos, lecciones y progreso del usuario.
- Crea cursos con portada, descripción corta y contenido detallado.
- Soporta lecciones con `video_url` (por ejemplo enlaces de YouTube).

## 🧱 Stack principal

- Python 3.10+
- FastAPI
- SQLAlchemy async + aiosqlite
- JWT (python-jose, passlib)

## ▶️ Cómo levantar el backend (desarrollo)

```bash
cd Backend-Elearning

# 1. (Opcional) Crear y activar entorno virtual en Windows
python -m venv .venv
.\.venv\Scripts\activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Inicializar/recargar la base de datos con datos de ejemplo
python seed.py

# 4. Levantar el servidor
python main.py
```

Puntos de acceso:

- API base: http://localhost:8000
- Documentación interactiva: http://localhost:8000/docs

## 🔑 Endpoints principales

- Autenticación
  - POST `/auth/register` – registro de usuario.
  - POST `/auth/token` – login (OAuth2, form-url-encoded).
  - GET `/auth/me` – datos del usuario autenticado.

- Cursos
  - GET `/courses` – lista de cursos (protegido).
  - GET `/courses/{id}` – detalle con lecciones (protegido).
  - POST `/courses` – crear curso (protegido).
  - PUT `/courses/{id}` – editar curso (protegido).
  - DELETE `/courses/{id}` – eliminar curso (protegido).
  - POST `/courses/{id}/enroll` – inscribir usuario en un curso.

- Lecciones
  - GET `/courses/{id}/lessons` – lecciones de un curso.

## 🗄️ Base de datos

- Motor: SQLite (`elearning.db`) usando `sqlite+aiosqlite`.
- Tablas principales: `users`, `courses`, `lessons`, `user_progress`.
- El script `seed.py` borra y recrea las tablas, y carga:
  - Usuario de ejemplo: `admin / admin123`.
  - Varios cursos con lecciones y URLs de video.

## 🔐 Seguridad

- Autenticación por token Bearer (`Authorization: Bearer <token>`).
- Dependencia `get_current_user` protege las rutas de cursos.

---

Desarrollado por Silva Industries con ❤️ para acompañar al frontend React de la plataforma.
