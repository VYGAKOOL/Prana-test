# Profile API

A production-ready REST API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy 2.0 async**, and **Alembic**. Users can register, log in, and download a PDF of their profile.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| Database | PostgreSQL 16 |
| ORM | SQLAlchemy 2.0 (async) |
| Driver | asyncpg |
| Migrations | Alembic |
| Auth | JWT (python-jose) + bcrypt |
| PDF | ReportLab |
| Container | Docker + docker-compose |
| Tests | pytest + pytest-asyncio |

---

## Quick Start

```bash
# 1. Clone the repo
git clone <your-repo-url>
cd fastapi-profile-app

# 2. (Optional) Copy env file and customise
cp .env.example .env

# 3. Start everything — DB + migrations + API
docker compose up --build
```

The API will be available at **http://localhost:8000**

Interactive docs: **http://localhost:8000/docs**

---

## Project Structure

```
fastapi-profile-app/
├── app/
│   ├── core/
│   │   ├── config.py        # Pydantic settings
│   │   ├── database.py      # Async engine, session, Base
│   │   └── security.py      # JWT + bcrypt helpers
│   ├── models/
│   │   └── user.py          # SQLAlchemy User model
│   ├── schemas/
│   │   └── user.py          # Pydantic request/response schemas
│   ├── crud/
│   │   └── user.py          # DB queries (no business logic)
│   ├── services/
│   │   └── pdf.py           # PDF generation with ReportLab
│   ├── routers/
│   │   ├── deps.py          # FastAPI dependencies (current user)
│   │   ├── auth.py          # POST /auth/register, POST /auth/login
│   │   └── profile.py       # GET /profile/me, GET /profile/me/pdf
│   └── main.py              # App factory + router registration
├── alembic/
│   ├── versions/
│   │   └── 0001_create_users.py
│   └── env.py               # Async-aware Alembic env
├── tests/
│   ├── conftest.py          # SQLite in-memory fixtures
│   └── test_auth_and_profile.py
├── Dockerfile
├── docker-compose.yml
├── alembic.ini
├── pytest.ini
└── requirements.txt
```

---

## API Endpoints

### Auth

| Method | Path | Auth | Description |
|---|---|---|---|
| `POST` | `/auth/register` | ❌ | Register a new user |
| `POST` | `/auth/login` | ❌ | Login and receive JWT |

**Register body:**
```json
{
  "name": "Jane",
  "surname": "Doe",
  "email": "jane@example.com",
  "date_of_birth": "1990-06-15",
  "password": "mysecretpass"
}
```

**Login body:**
```json
{
  "email": "jane@example.com",
  "password": "mysecretpass"
}
```

Both return:
```json
{
  "access_token": "<jwt>",
  "token_type": "bearer",
  "user": { "id": 1, "name": "Jane", ... }
}
```

### Profile (requires `Authorization: Bearer <token>`)

| Method | Path | Description |
|---|---|---|
| `GET` | `/profile/me` | Get profile as JSON |
| `GET` | `/profile/me/pdf` | Download profile as PDF |

---

## Running Tests

Tests run against an **in-memory SQLite** database — no Docker needed:

```bash
# Install deps locally (use a venv)
pip install -r requirements.txt
pip install aiosqlite  # extra for tests

# Run tests
pytest -v
```

---

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `POSTGRES_USER` | `appuser` | DB user |
| `POSTGRES_PASSWORD` | `apppassword` | DB password |
| `POSTGRES_DB` | `appdb` | DB name |
| `SECRET_KEY` | `supersecretkey...` | JWT signing key — **change in production** |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `30` | JWT lifetime |

---

## Database & Migrations

Migrations run automatically on container startup via `alembic upgrade head`.

To create a new migration after changing models:
```bash
docker compose exec app alembic revision --autogenerate -m "describe change"
```

---

## Connection Pooling

Configured in `app/core/database.py`:
- `pool_size = 10` — number of persistent connections
- `max_overflow = 20` — extra connections under load
- `pool_pre_ping = True` — validates connections before use
- `pool_recycle = 3600` — recycles connections every hour
