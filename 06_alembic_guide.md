# STEP 6 — Alembic: Database Migrations

**Why?** `create_all()` (step 2) only creates *new* tables. It can't add a column to a table that already exists.
Alembic is like **Git for your database**: every schema change is saved as a small "migration" file you can apply or undo.

Run every command from the project folder (where `models.py` and `db.py` are).

---

## 6.1 Set up Alembic (once per project)

```bash
alembic init migrations
```

This creates `alembic.ini` and a `migrations/` folder.

## 6.2 Edit `migrations/env.py` (2 small changes)

**a)** Find the line `config = context.config` and add these lines **right below it**:

```python
from sqlmodel import SQLModel
from db import DATABASE_URL
import models  # noqa: F401

config.set_main_option("sqlalchemy.url", DATABASE_URL)
```

**b)** Find `target_metadata = None` and change it to:

```python
target_metadata = SQLModel.metadata
```

## 6.3 Edit `migrations/script.py.mako` (1 line)

Find `import sqlalchemy as sa` and add **below** it:

```python
import sqlmodel
```

(SQLModel uses its own string type; without this line, migration files crash with `NameError: name 'sqlmodel' is not defined`.)

---

## 6.4 Make a schema change

Open `models.py` and add a new field to `Task`:

```python
    done: bool = False
    priority: int | None = None   # NEW column
```

## 6.5 Generate the migration

```bash
alembic revision --autogenerate -m "add priority to task"
```

Alembic compares `models.py` with Neon and writes a new file in `migrations/versions/`.
**Open it and read it** — you should see `op.add_column('task', ...)`.

## 6.6 Apply it to Neon

```bash
alembic upgrade head
```

Check Neon Console → Tables → `task`: the `priority` column is there, and your old rows are still there.

---

## Useful commands

| Command | What it does |
|---|---|
| `alembic revision --autogenerate -m "msg"` | Create a migration from your model changes |
| `alembic upgrade head` | Apply all pending migrations |
| `alembic downgrade -1` | Undo the last migration |
| `alembic current` | Show which migration the database is on |
| `alembic history` | List all migrations |

## Rules to remember

1. Change `models.py` → `revision --autogenerate` → **read the file** → `upgrade head`.
2. New columns on tables that already have rows should be optional (`| None = None`) or have a default.
3. Commit the `migrations/` folder to Git so your team gets the same schema.
4. In a new project, let Alembic create the tables from the start (skip `create_all()`).
