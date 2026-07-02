from datetime import datetime

from app.database.database import Database
from app.models.task import Task


class TaskService:

    def __init__(self):
        self.db = Database()

    def create_task(self, task: Task):

        cursor = self.db.cursor()

        cursor.execute(
            """
            INSERT INTO tasks (
                title,
                description,
                project,
                priority,
                status,
                due_date,
                created_at,
                completed_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                task.title,
                task.description,
                task.project,
                task.priority,
                task.status,
                task.due_date,
                datetime.now().isoformat(),
                task.completed_at,
            ),
        )

        self.db.commit()

        return cursor.lastrowid

    def get_task_count(self):

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM tasks
            WHERE status='Open'
            """
        )

        return cursor.fetchone()[0]