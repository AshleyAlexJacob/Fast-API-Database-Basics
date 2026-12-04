"""
db.py - ONE place for the database connection (shared by scripts 01-05).

It reads DATABASE_URL from .env and creates the "engine".
The engine is the bridge between Python and your Neon database.
"""

import os

from dotenv import load_dotenv
from sqlmodel import create_engine

load_dotenv()  # load variables from the .env file

DATABASE_URL = os.getenv("DB_URL")

# Tell SQLAlchemy to use the psycopg (v3) driver
DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+psycopg://")

engine = create_engine(
    DATABASE_URL,
    echo=False,          # set to True to see the SQL that runs
    pool_pre_ping=True,  # Neon sleeps when idle - this checks the connection first
)
