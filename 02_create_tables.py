"""
STEP 2 - Create tables from our models

Run:  python 02_create_tables.py
Then open Neon Console -> Tables. You should see "project" and "task".

Note: create_all() only creates tables that do NOT exist yet.
It never changes an existing table - that is what Alembic is for (step 6).
"""

from sqlmodel import SQLModel

from db import engine
import models  # noqa: F401  (importing registers the tables with SQLModel)

SQLModel.metadata.create_all(engine)
print("Tables created:", list(SQLModel.metadata.tables))
