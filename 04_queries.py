"""
STEP 4 - Queries: filter, sort, limit

Run:  python 04_queries.py
select(Task) is like SQL "SELECT * FROM task".
We add .where(), .order_by(), .limit() to shape the result.
"""

from sqlmodel import Session, select

from db import engine
from models import Task

with Session(engine) as session:

    # Add some sample data
    session.add_all([
        Task(title="Write report", done=True),
        Task(title="Call client"),
        Task(title="Deploy API"),
        Task(title="Fix bug", done=True),
    ])
    session.commit()

    # 1. WHERE - only unfinished tasks
    pending = session.exec(select(Task).where(Task.done == False)).all()  # noqa: E712
    print("Pending:", [t.title for t in pending])

    # 2. ORDER BY - sort by title A -> Z
    by_title = session.exec(select(Task).order_by(Task.title)).all()
    print("Sorted:", [t.title for t in by_title])

    # 3. LIMIT - only the first 2
    first_two = session.exec(select(Task).limit(2)).all()
    print("First two:", [t.title for t in first_two])

    # 4. FIRST - one result (or None)
    bug = session.exec(select(Task).where(Task.title == "Fix bug")).first()
    print("Found:", bug)

    # 5. CONTAINS - search inside text
    found = session.exec(select(Task).where(Task.title.contains("API"))).all()
    print("Search 'API':", [t.title for t in found])
