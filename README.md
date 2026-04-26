# Hospital Management API

This repository contains a FastAPI‑based backend for a hospital management system. The service provides CRUD operations for users, roles, doctors, patients, appointments, departments, relations and symptoms and implements JWT authentication.

---

## Design Overview

- **Framework:** [FastAPI](https://fastapi.tiangolo.com/) with SQLAlchemy ORM.
- **Authentication:** OAuth2 password flow using JWT tokens. Login accepts form data; registration uses JSON.
- **Database:** SQLAlchemy models in `app/models`; DB session dependency in `app/databases/db.py`.
- **Schemas:** Pydantic models under `app/schemas` for request validation and response serialization.
- **Services:** Business logic resides in `app/services/*_services.py` classes.
- **API structure:** Routers under `app/api/v1/endpoints`, included via `app/api/v1/api.py`.
## Key Endpoints

| Path                    | Method              | Description                     |
| ----------------------- | ------------------- | ------------------------------- |
| `/api/v1/auth/register` | POST                | Create user and return token    |
| `/api/v1/auth/login`    | POST                | Form‑based login, returns token |
| `/api/v1/auth/me`       | GET                 | Get current user profile        |
| `/api/v1/role/`         | GET                 | List roles                      |
| `/api/v1/role/{id}`     | GET/PUT/DELETE/POST | Role CRUD                       |

| _similar for_ `user`, `doctor`, `patient`, `department`, `appointment`, `relation`, `symptom`

## Data Models

Each entity has a corresponding SQLAlchemy model and Pydantic schemas with `Base`, `Create`, `Read`, and `Update` variants. `Read` schemas use `model_config = {"from_attributes": True}` for ORM conversion.

## Development

1. Create and activate a virtual environment: `python -m venv .venv && source .venv/bin/activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Start a PostgreSQL server locally on `localhost:5432`, or run `docker compose up` to launch the project services.
4. Apply DB migrations: `python -m alembic upgrade head`
5. Start server: `uvicorn app.main:app --reload`
6. Use `/docs` for interactive OpenAPI UI.

## Testing

### Local migration + tests

Run:

`./scripts/run_local_checks.sh`

This will:
- apply migrations (`alembic upgrade head`)
- run test suite (`pytest -q`)

### Docker deploy + post-deploy tests

Run:

`./scripts/deploy_and_test_docker.sh`

This will:
- build and deploy containers (`docker compose up -d --build`)
- apply migrations in the running web container
- run tests in the running web container
- run an HTTP smoke test after deploy succeeds

## Future Work

- Add pagination and filtering to list endpoints
- Implement role‑based permissions
- Add logging & error tracking
- Write comprehensive integration tests
