"""
STEP 3 - CRUD: Create, Read, Update, Delete

Run:  python 03_crud.py
A Session is a short "conversation" with the database:
add / change things, then commit() to save them.
"""

from sqlmodel import Session, select

from db import engine
from models import Task

with Session(engine) as session:

    # ---------- CREATE ----------
    # task1 = Task(title="Learn SQLModel")
    # task2 = Task(title="Set up Neon")
    # session.add(task1)
    # session.add(task2)
    # session.commit()          # save to Neon
    # session.refresh(task1)    # reload to get the id Neon gave it
    # print("Created:", task1)

    # task3 = Task(id=3, title="Create connection file", status=True)
    # session.add(task3)
    # session.commit()
    
    # # ---------- READ ----------
    # one = session.get(Task, task1.id)            # by primary key
    # one = session.get(Task, 1) 
        
    # print("Read one:", one)

    all_tasks = session.exec(select(Task)).all()  # every row
    print("Read all:", all_tasks)

    # # ---------- UPDATE ----------
    # one.done = True
    # session.add(one)
    # session.commit()
    # print("Updated:", session.get(Task, one.id))

    # # ---------- DELETE ----------
    # task2 = session.get(Task, 2)
    # session.delete(task2)
    # session.commit()
    # print("Deleted task2. Tasks left:", session.exec(select(Task)).all())
