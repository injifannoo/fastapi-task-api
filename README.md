# FastAPI Task Management API

A backend REST API for managing users and tasks, built with FastAPI, SQLAlchemy, PostgreSQL, and Docker.

This project is part of my backend engineering training focused on building production-oriented Python APIs with clean architecture, database integration, automated testing, and containerization.

## Tech Stack

- Python 3.12
- FastAPI
- Uvicorn
- SQLAlchemy
- PostgreSQL 16
- psycopg2
- Pydantic
- Pytest
- Docker
- Docker Compose
- OpenAPI / Swagger

## Architecture

The project follows a layered structure separating API routing, schemas, services, database configuration, and models.

```text
app/
├── core/
│   └── config.py
├── databases/
│   ├── database.py
│   └── models.py
├── routers/
│   ├── tasks.py
│   ├── users.py
│   └── __init__.py
├── schemas/
│   ├── task.py
│   ├── user.py
│   └── __init__.py
├── services/
│   ├── task_service.py
│   ├── user_service.py
│   └── __init__.py
├── __init__.py
└── main.py


tests/
├── conftest.py
├── test_users.py
└── __init__.py
```

## Features

- FastAPI REST API
- User management
- Task management
- PostgreSQL database
- SQLAlchemy ORM
- Pydantic request/response validation
- Service layer
- API routers
- Dockerized development environment
- PostgreSQL health checks
- Automated tests with Pytest
- Interactive Swagger API documentation

## API

Root Endpoint

```bash
GET /
```

Response:

```bash
{
  "message": "Task Management API"
}
```

User Endpoints

```bash
POST /api/v1/users/
```

Creates a new user.

Example request:

```bash
{
"name": "Test User",
"email": "test@example.com",
"password": "TestPassword123"
}
```

Task Endpoints

Task endpoints are available under:

```bash
/api/v1/tasks/
```

See the Swagger documentation for the currently implemented operations.

## API Documentation

After starting the application, Swagger UI is available at:

```bash
http://localhost:8000/docs
```

OpenAPI JSON:

```bash
http://localhost:8000/openapi.json
```

## Requirements

Before running the project, install:

- Python 3.12+
- Docker Desktop
- Docker Compose

## Environment Variables

Create a .env file in the project root.

Example:

```bash
POSTGRES_USER=postgres
POSTGRES_PASSWORD=password
POSTGRES_DB=taskdb
DATABASE_URL=postgresql://postgres:password@localhost:5432/taskdb
```

For Docker Compose, the API container automatically uses the PostgreSQL service name:

```bash
postgresql://postgres:password@db:5432/taskdb
```

The .env file is intentionally excluded from Git.

Use .env.example as the configuration template.

## Running with Docker

1. Clone the repository

```bash
   git clone https://github.com/YOUR_USERNAME/fastapi-task-api.git
   cd fastapi-task-api
```

2. Create the environment file

Copy .env.example to .env.

On PowerShell:

```bash
Copy-Item .env.example .env
```

3. Start the application

```bash
docker compose up -d --build
```

4. Check containers

```bash
docker compose ps
```

The API and database containers should be running.

The PostgreSQL container should report:

```bash
healthy
```

5. Open the API

```bash
http://localhost:8000
```

6. Open Swagger

```bash
http://localhost:8000/docs
```

## Running Tests

Run the tests inside the API container:

```bash
docker compose exec api pytest -v
```

Example:

```bash
============================= test session starts =============================

tests/test_users.py::test_create_user PASSED

============================== 1 passed =======================================
```

## Database

PostgreSQL runs as a Docker service.

The application connects to PostgreSQL using the Docker Compose service name:

```bash
db
```

Therefore, inside Docker the database URL is:

```bash
postgresql://postgres:password@db:5432/taskdb
```

The database data is persisted using a Docker named volume:

```bash
postgres_data
```

## Useful Docker Commands

Start services:

```bash
docker compose up -d
```

Build and start:

```bash
docker compose up -d --build
```

Stop services:

```bash
docker compose down
```

View running services:

```bash
docker compose ps
```

View API logs:

```bash
docker compose logs api
```

Follow API logs:

```bash
docker compose logs -f api
```

View database logs:

```bash
docker compose logs db
```

Open a shell inside the API container:

```bash
docker compose exec api sh
```

Open PostgreSQL:

```bash
docker compose exec db psql -U postgres -d taskdb
```

Run tests:

```bash
docker compose exec api pytest -v
```

## Development Without Docker

A local Python virtual environment can also be used for development.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the API:

```bash
uvicorn app.main:app --reload
```

However, when using the Docker PostgreSQL setup, running the application and tests directly from Windows requires the database connection configuration to point to the Docker database correctly.

For a consistent development environment, Docker Compose is recommended.

## Project Goals

This project is designed to practice:

1. FastAPI application development
2. REST API design
3. SQLAlchemy ORM
4. PostgreSQL integration
5. Pydantic validation
6. Layered backend architecture
7. Automated API testing
8. Docker containerization
9. Docker Compose service orchestration
10. Environment-based configuration
11. API documentation with OpenAPI
12. Backend engineering best practices

## Future Improvements

Planned improvements include:

- JWT authentication
- Password hashing
- User authentication and authorization
- Role-based access control
- Task ownership
- Pagination
- Filtering and searching
- Proper HTTP status codes
- Database migrations with Alembic
- Comprehensive test coverage
- Integration testing
- Test database isolation
- CI/CD with GitHub Actions
- Production configuration
- API rate limiting
- Structured logging
- Error handling
- Health check endpoints
- PostgreSQL production hardening

## Learning Outcomes

The project demonstrates practical experience with:

- Python backend development
- FastAPI
- RESTful API development
- Relational databases
- ORM-based database access
- Containerization
- Automated testing
- Environment configuration
- Backend project organization
- License

This project is intended for educational and portfolio purposes.

A license can be added when the project is prepared for public reuse.
