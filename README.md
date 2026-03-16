# User CRUD API — Python, FastAPI, SQLAlchemy, PostgreSQL

A RESTful API built with **Python** and **FastAPI**, using **SQLAlchemy** ORM against a **PostgreSQL** database. Mirrors the [go-gin-rest-api](https://github.com/basitkhan32/go-gin-rest-api) project — same routes, same auth flow, same `X-API-KEY` middleware, same soft-delete pattern — implemented in Python.

Interactive API docs auto-generated at `/docs` (Swagger UI) and `/redoc`.

---

## Stack

| | Technology |
|---|---|
| Language | Python 3.12 |
| Framework | FastAPI 0.115 |
| ORM | SQLAlchemy 2.0 |
| Database | PostgreSQL (psycopg2) |
| Validation | Pydantic v2 |
| Config | python-dotenv |
| Server | Uvicorn |

---

## Project Structure

```
.
├── app/
│   ├── main.py               # Entry point — mounts routers, runs AutoMigrate
│   ├── database.py           # SQLAlchemy engine, session, Base, get_db dependency
│   └── modules/
│       ├── auth/
│       │   ├── controller.py # register, login, update_password logic
│       │   ├── schemas.py    # Pydantic request models with validation
│       │   └── routes.py     # Mounts /auth/* routes
│       └── user/
│           ├── controller.py # CRUD handlers with soft-delete
│           ├── middleware.py # require_api_key FastAPI dependency
│           ├── model.py      # User SQLAlchemy model (with deleted_at)
│           ├── schemas.py    # UserCreate, UserUpdate, UserResponse
│           └── routes.py     # Public + protected route groups
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## API Endpoints

### Auth — Public (no authentication required)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/auth/register` | Register a new user |
| `POST` | `/auth/login` | Login with email and password |
| `POST` | `/auth/update-password` | Update password for an existing user |

### User — Public

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/user/create` | Create a user (no API key needed) |

### User — Protected (requires `X-API-KEY` header)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/user/` | Create a user |
| `GET` | `/user/all` | Get all users |
| `GET` | `/user/{id}` | Get a single user by ID |
| `PUT` | `/user/{id}` | Update a user by ID |
| `DELETE` | `/user/{id}` | Soft-delete a user by ID |

> All protected routes require the header: `X-API-KEY: <your-key>`
> Requests without it receive `401 Unauthorized`.

---

## Request & Response Examples

### POST `/auth/register`
```json
// Request
{
  "name": "John Doe",
  "email": "john@example.com",
  "age": 28,
  "password": "secret123",
  "confirm_password": "secret123"
}

// Response 201
{ "message": "User registered successfully", "user": { "id": 1, "name": "John Doe", ... } }
```

### POST `/auth/login`
```json
// Request
{ "email": "john@example.com", "password": "secret123" }

// Response 200
{ "message": "User logged in successfully", "user": { ... } }
```

### GET `/user/all` *(X-API-KEY required)*
```json
// Response 200
{ "message": "Users fetched successfully", "users": [ { "id": 1, ... } ] }
```

### PUT `/user/{id}` *(X-API-KEY required)*
```json
// Request
{ "name": "Jane Doe", "age": 30 }

// Response 200
{ "message": "User updated successfully", "user": { "id": 1, "name": "Jane Doe", ... } }
```

---

## Data Model

### User

| Field | Type | Notes |
|-------|------|-------|
| `id` | `int` | Primary key, auto-increment |
| `name` | `str` | Required |
| `email` | `str` | Required, unique, validated as email |
| `age` | `int` | Required |
| `password` | `str` | Excluded from all API responses |
| `created_at` | `datetime` | Set by database |
| `updated_at` | `datetime` | Auto-updated on change |
| `deleted_at` | `datetime \| None` | Soft delete — `None` means active |

---

## Getting Started

### Prerequisites
- Python 3.12+
- PostgreSQL running locally

### 1. Clone & set up virtual environment

```bash
git clone https://github.com/basitkhan32/fastapi-rest-api.git
cd fastapi-rest-api
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
```

Edit `.env`:

```env
PORT=8000
DB_URL=postgresql://user:password@localhost:5432/fastapi_crud
```

### 3. Run

```bash
# Development with hot reload
uvicorn app.main:app --reload --port 8000

# Production
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

Tables are created automatically on startup via `Base.metadata.create_all()`.

Open **http://localhost:8000/docs** for interactive Swagger UI.

---

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `PORT` | Port the server listens on | `8000` |
| `DB_URL` | Full PostgreSQL connection string | `postgresql://user:pass@localhost:5432/mydb` |

---

## Author

**Abdul Basit Khan** — [@basitkhan32](https://github.com/basitkhan32)
