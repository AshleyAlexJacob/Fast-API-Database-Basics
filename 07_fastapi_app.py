"""
STEP 7 - FastAPI + Neon with ASYNC SQLAlchemy

Run:   fastapi dev 07_fastapi_app.py
Open:  http://127.0.0.1:8000/docs

Same Task API as the FastAPI day, but tasks are now saved in Neon.
Stop the server, start it again -> your tasks are still there!

Tables are created by Alembic (step 6), so we do not call create_all() here.
"""

import os

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel import SQLModel, select
from sqlmodel.ext.asyncio.session import AsyncSession

from models import Task

# ---------- 1. Async engine ----------
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# Use the async driver (asyncpg). asyncpg does not understand
# "?sslmode=...&channel_binding=..." so we cut that part off
# and turn SSL on with connect_args instead.
ASYNC_URL = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://").split("?")[0]

engine = create_async_engine(ASYNC_URL, connect_args={"ssl": "require"}, pool_pre_ping=True)


# ---------- 2. Session dependency ----------
async def get_session():
    async with AsyncSession(engine) as session:
        yield session


# ---------- 3. Request model (what the client sends) ----------
class TaskCreate(SQLModel):
    title: str
    project_id: int | None = None


app = FastAPI(title="Task API + Neon")


# ---------- 4. Endpoints ----------
@app.get("/tasks")
async def list_tasks(session: AsyncSession = Depends(get_session)) -> list[Task]:
    result = await session.exec(select(Task))
    return result.all()


@app.post("/tasks")
async def create_task(data: TaskCreate, session: AsyncSession = Depends(get_session)) -> Task:
    task = Task(title=data.title, project_id=data.project_id)
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task


@app.get("/tasks/{task_id}")
async def get_task(task_id: int, session: AsyncSession = Depends(get_session)) -> Task:
    task = await session.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    return task


@app.patch("/tasks/{task_id}/done")
async def mark_done(task_id: int, session: AsyncSession = Depends(get_session)) -> Task:
    task = await session.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    task.done = True
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task


@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int, session: AsyncSession = Depends(get_session)):
    task = await session.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    await session.delete(task)
    await session.commit()
    return {"deleted": task_id}
