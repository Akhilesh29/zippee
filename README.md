## Task Manager API

A simple RESTful Task Manager API built with Django and Django REST Framework. It supports user registration/login using JWT, CRUD operations on tasks, and includes Swagger / ReDoc documentation and tests.

### Installation

1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Apply migrations:

```bash
python manage.py migrate
```

4. Run the development server:

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`.

### Authentication

This project uses JWT authentication via `djangorestframework-simplejwt`.

- **Register**: `POST /api/auth/register/`
  - Request body:
    - `username` (string, required)
    - `password` (string, required, min 8 chars)
- **Login (obtain tokens)**: `POST /api/auth/login/`
  - Request body:
    - `username`
    - `password`
  - Response:
    - `access` (JWT access token)
    - `refresh` (JWT refresh token)
- **Refresh token**: `POST /api/auth/token/refresh/`
  - Request body:
    - `refresh`

Include the access token in the `Authorization` header for protected endpoints:

```http
Authorization: Bearer <access_token>
```

### Task Endpoints

All task endpoints are under the `/api/` prefix.

- **List tasks**: `GET /api/tasks/`
- **Retrieve task**: `GET /api/tasks/{id}/`
- **Create task** (authenticated): `POST /api/tasks/`
  - Example body:
    - `title`: string
    - `description`: string (optional)
- **Update task** (authenticated): `PUT /api/tasks/{id}/`
  - Example body:
    - `title`: string
    - `description`: string
    - `completed`: boolean
- **Delete task** (authenticated): `DELETE /api/tasks/{id}/`

Tasks are always scoped to the authenticated user; each user only sees and manages their own tasks.

### API Documentation

Interactive API documentation is available after starting the server:

- Swagger UI: `http://127.0.0.1:8000/swagger/`
- ReDoc: `http://127.0.0.1:8000/redoc/`
- OpenAPI schema (JSON/YAML): `http://127.0.0.1:8000/swagger.json` or `http://127.0.0.1:8000/swagger.yaml`

### Running Tests

To run the unit tests:

```bash
python manage.py test
```

The test suite covers:

- User registration and JWT login.
- Authenticated CRUD operations on tasks.
- Rejection of unauthenticated task creation.

