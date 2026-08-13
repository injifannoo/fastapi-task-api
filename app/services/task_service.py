from app.databases.models import Task


def create_task(db, task):
    db_task = Task(
        name=task.task_name,
        duration=task.duration,
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def get_tasks(db, task):
    return db.query(Task).all()
