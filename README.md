# Database Layer — Neon DB, SQLModel, Alembic, Async FastAPI

Run the steps **in order**. Each one builds on the one before.

| Step | File | What you learn |
|---|---|---|
| 0 | `.env`, `db.py`, `models.py` | Connection string, engine, table classes (shared by all steps) |
| 1 | `01_test_connection.py` | Connect to Neon |
| 2 | `02_create_tables.py` | Turn models into tables |
| 3 | `03_crud.py` | Create, read, update, delete |
| 4 | `04_queries.py` | where, order_by, limit, first |
| 5 | `05_relationships.py` | One Project → many Tasks |
| 6 | `06_alembic_guide.md` | Migrations: change the schema safely |
| 7 | `07_fastapi_app.py` | FastAPI + Neon with async SQLAlchemy |

## Setup

```bash
# 1. Virtual environment
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 2. Install
pip install -r requirements.txt

# 3. Connection string
#    Copy .env.example to .env and paste your Neon connection string
```

Python 3.10 or newer is needed.

## Run

```bash
python 01_test_connection.py
python 02_create_tables.py
python 03_crud.py
python 04_queries.py
python 05_relationships.py
# Step 6: follow 06_alembic_guide.md
fastapi dev 07_fastapi_app.py      # then open http://127.0.0.1:8000/docs
```

## Common errors

| Error | Fix |
|---|---|
| `AttributeError: 'NoneType' object has no attribute 'replace'` | `.env` is missing or not in this folder |
| `password authentication failed` | Copy the connection string again from Neon |
| `relation "task" does not exist` | Run `02_create_tables.py` first |
| `NameError: name 'sqlmodel' is not defined` (Alembic) | Add `import sqlmodel` to `migrations/script.py.mako` |
| `unexpected keyword argument 'channel_binding'` | Use the async URL code from `07_fastapi_app.py` (it removes `?sslmode=...`) |
| `SSL connection has been closed unexpectedly` | Neon was asleep — `pool_pre_ping=True` handles it; just retry |
