# Banking Backend

API REST para un sistema bancario, construida con Django 5.2 y Django REST Framework. Incluye autenticación JWT, gestión de usuarios y perfiles, documentación Swagger y despliegue local con Docker Compose y PostgreSQL.

## Stack

- Python 3.10+
- Django 5.2
- Django REST Framework
- Simple JWT
- PostgreSQL 15
- Docker & Docker Compose
- pytest

## Estructura del proyecto

```
banking-backend/
├── authentication/     # Registro, login y refresh JWT
├── users/              # Modelo User, Profile y endpoints /me
├── config/             # Settings, URLs y configuración Django
├── docker-compose.yml
├── Dockerfile
├── entrypoint.sh
├── manage.py
└── requirements.txt
```

## Requisitos

- Python 3.10 o superior
- Docker Desktop (para ejecutar con PostgreSQL en contenedor)
- pip

## Inicio rápido con Docker

La forma más sencilla de levantar la API con PostgreSQL:

```bash
docker compose up --build
```

Esto inicia:

| Servicio | Puerto | Descripción |
|----------|--------|-------------|
| `web`    | 8000   | API Django (migraciones automáticas al arrancar) |
| `db`     | 5432   | PostgreSQL 15 |

- API: http://localhost:8000
- Swagger: http://localhost:8000/swagger/
- Admin: http://localhost:8000/admin/

Para detener los servicios:

```bash
docker compose down
```

Para eliminar también el volumen de la base de datos:

```bash
docker compose down -v
```

## Desarrollo local (sin contenedor web)

Útil si prefieres correr Django directamente en tu máquina.

### 1. Levantar solo PostgreSQL

```bash
docker compose up db -d
```

### 2. Configurar variables de entorno

```bash
cp .env.example .env
```

Edita `.env` si necesitas cambiar credenciales o el `SECRET_KEY`.

### 3. Instalar dependencias y migrar

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
```

### 4. Arrancar el servidor

```bash
python manage.py runserver
```

## Variables de entorno

| Variable       | Descripción                                      | Ejemplo |
|----------------|--------------------------------------------------|---------|
| `DATABASE_URL` | Conexión PostgreSQL. Si no está definida, usa SQLite | `postgres://banking_user:banking_password@localhost:5432/banking_db` |
| `SECRET_KEY`   | Clave secreta de Django                          | —       |
| `DEBUG`        | Modo debug (`True` / `False`)                    | `True`  |
| `ALLOWED_HOSTS`| Hosts permitidos, separados por coma             | `localhost,127.0.0.1` |

En Docker Compose, `DATABASE_URL` apunta al servicio `db` dentro de la red interna:

```
postgres://banking_user:banking_password@db:5432/banking_db
```

En desarrollo local con solo el contenedor de base de datos, usa `localhost` como host.

## API

### Autenticación (`/api/v1/auth/`)

| Método | Endpoint    | Auth     | Descripción              |
|--------|-------------|----------|--------------------------|
| POST   | `/register/`| Público  | Registro de usuario      |
| POST   | `/login/`   | Público  | Obtener tokens JWT       |
| POST   | `/refresh/` | Público  | Renovar access token     |

**Registro:**

```json
POST /api/v1/auth/register/
{
  "email": "user@example.com",
  "username": "user",
  "password": "12345678"
}
```

**Login:**

```json
POST /api/v1/auth/login/
{
  "email": "user@example.com",
  "password": "12345678"
}
```

Respuesta:

```json
{
  "access": "<token>",
  "refresh": "<token>"
}
```

En endpoints protegidos, envía el header:

```
Authorization: Bearer <access_token>
```

### Usuarios (`/api/v1/users/`)

| Método | Endpoint       | Auth | Descripción              |
|--------|----------------|------|--------------------------|
| GET    | `/me/`         | JWT  | Datos del usuario actual |
| GET    | `/me/profile/` | JWT  | Perfil del usuario       |
| PUT    | `/me/profile/` | JWT  | Actualizar perfil        |

**Actualizar perfil:**

```json
PUT /api/v1/users/me/profile/
{
  "full_name": "Juan Pérez",
  "phone": "123456789",
  "address": "Calle 123"
}
```

## Tests

```bash
pytest
```

Con salida detallada:

```bash
pytest -v
```

Los tests usan SQLite por defecto si no hay `DATABASE_URL` definida. En CI se ejecutan contra PostgreSQL.

## CI

El workflow en `.github/workflows/ci.yml` corre en cada push/PR a `main`, `develop` y ramas `feature/*`:

1. Levanta PostgreSQL como servicio
2. Instala dependencias
3. Ejecuta migraciones
4. Corre `pytest`

## Apps Django

| App              | Responsabilidad                                      |
|------------------|------------------------------------------------------|
| `authentication` | Registro, login JWT, refresh token                   |
| `users`          | Modelo `User` (`AUTH_USER_MODEL`), `Profile`, `/me`  |

El modelo de usuario usa `email` como campo de login (`USERNAME_FIELD = 'email'`). Al crear un usuario se genera automáticamente un perfil vacío mediante signal.
