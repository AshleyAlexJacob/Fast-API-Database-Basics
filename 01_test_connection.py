"""
STEP 1 - Test the connection to Neon

Run:  python 01_test_connection.py
You should see the Postgres version printed. If yes -> Neon is connected!
"""

from sqlalchemy import text

from db import engine

with engine.connect() as connection:
    result = connection.execute(text("SELECT * FROM dummy;"))
    print("Connected to Neon!")
    print(result.fetchall()) 
