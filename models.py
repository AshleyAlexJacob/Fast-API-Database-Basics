"""
models.py - our tables, written as Python classes (shared by every script).

    Project  1 ---- many  Task
    (one project has many tasks, each task belongs to one project)

Each class with table=True becomes a table in Neon.
Each attribute becomes a column.
"""

from sqlmodel import Field, Relationship, SQLModel


class Project(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str

    # Not a column - lets us write project.tasks
    tasks: list["Task"] = Relationship(back_populates="project")


class Task(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    done: bool = False

    # Foreign key column: which project does this task belong to?
    project_id: int | None = Field(default=None, foreign_key="project.id")

    # Not a column - lets us write task.project
    project: Project | None = Relationship(back_populates="tasks")
