from datetime import datetime, date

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
                title, description, project, priority,
                status, due_date, created_at, completed_at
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

    def get_all_open_tasks(self):
        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT *
            FROM tasks
            WHERE status = 'Open'
            ORDER BY due_date IS NULL, due_date ASC, priority DESC
            """
        )

        return [self._row_to_task(row) for row in cursor.fetchall()]

    def get_task_count(self):
        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM tasks
            WHERE status = 'Open'
            """
        )

        return cursor.fetchone()[0]

    def get_due_today_count(self):
        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM tasks
            WHERE status = 'Open'
            AND due_date = ?
            """,
            (date.today().isoformat(),)
        )

        return cursor.fetchone()[0]

    def get_overdue_count(self):
        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM tasks
            WHERE status = 'Open'
            AND due_date < ?
            """,
            (date.today().isoformat(),)
        )

        return cursor.fetchone()[0]

    def complete_task(self, task_id: int):
        cursor = self.db.cursor()

        cursor.execute(
            """
            UPDATE tasks
            SET status = 'Complete',
                completed_at = ?
            WHERE id = ?
            """,
            (datetime.now().isoformat(), task_id)
        )

        self.db.commit()

    def _row_to_task(self, row):
        return Task(
            id=row["id"],
            title=row["title"],
            description=row["description"],
            project=row["project"],
            priority=row["priority"],
            status=row["status"],
            due_date=row["due_date"],
            created_at=row["created_at"],
            completed_at=row["completed_at"],
        )