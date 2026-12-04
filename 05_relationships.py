"""
STEP 5 - Relationships: one Project has many Tasks

Run:  python 05_relationships.py
The foreign key (task.project_id) links each task to a project.
Relationship() lets us move between them in Python:
    project.tasks   -> list of tasks
    task.project    -> the project
"""

from sqlmodel import Session, select

from db import engine
from models import Project, Task

with Session(engine) as session:

    # Create a project WITH its tasks in one go
    # project = Project(
    #     name="Agentic AI Course",
    #     tasks=[
    #         Task(title="Prepare slides"),
    #         Task(title="Write sample code"),
    #     ],
    # )
    # session.add(project)
    # session.commit()
    # session.refresh(project)

    # # Add one more task by setting task.project
    # extra = Task(title="Record demo", project=project)
    # session.add(extra)
    # session.commit()

    # # Project -> its tasks
    # print(f"Tasks in '{project.name}':")
    # for task in project.tasks:
    #     print("  -", task.title)

    # # Task -> its project
    # task = session.exec(select(Task).where(Task.title == "Record demo")).first()
    # print(f"'{task.title}' belongs to project: {task.project.name}")

    #  project = Project(
    #         name="Midterm Project",
    #         tasks=[
    #             Task(title="Selet Project Idea"),
    #             Task(title="Draft Proposal from AI"),
    #             Task(title="Submit Proposal"),
    #             Task(title="Get Feedback"),
    #             Task(title="Initiate Implementation"),
    #             Task(title="Create Repository"),
    #             Task(title="Draft Implementation Spec using AI"),
    #             Task(title="Implement Feature 1 using AI"),
    #             Task(title="Implement Feature 2 using AI"),
    #             Task(title="Implement Feature 3 using AI"),
    #             Task(title="Test Features using AI"),
    #             Task(title="Prepare Demo"),
    #             Task(title="Dodge questions"),
    #             Task(title="Get Feedback")
    #         ],
     
    #     )

    #  session.add(project)
    #  session.commit()
    #  session.refresh(project)

    tasks_to_be_done_by_ai = session.exec(select(Task).where(Task.title.contains("AI"))).all()

    for task in tasks_to_be_done_by_ai:
        print(f"Task: {task.title}, Project: {task.project.name}")

