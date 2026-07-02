from datetime import datetime

from app.database.database import Database
from app.models.project import Project


class ProjectService:

    def __init__(self):
        self.db = Database()

    def create_project(self, project: Project):
        cursor = self.db.cursor()

        cursor.execute(
            """
            INSERT INTO projects (
                name,
                color,
                created_at
            )
            VALUES (?, ?, ?)
            """,
            (
                project.name,
                project.color,
                datetime.now().isoformat(),
            ),
        )

        self.db.commit()
        return cursor.lastrowid

    def get_all_projects(self):
        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT *
            FROM projects
            ORDER BY name
            """
        )

        return [
            Project(
                id=row["id"],
                name=row["name"],
                color=row["color"],
                created_at=row["created_at"],
            )
            for row in cursor.fetchall()
        ]

    def create_default_projects(self):
        defaults = [
            ("Maury Regional", "#2563EB"),
            ("Silver Creek", "#F97316"),
            ("Cherry Grove", "#16A34A"),
            ("Elevate Productions", "#9333EA"),
            ("Personal", "#6B7280"),
        ]

        cursor = self.db.cursor()

        for name, color in defaults:
            cursor.execute(
                """
                INSERT OR IGNORE INTO projects (
                    name,
                    color,
                    created_at
                )
                VALUES (?, ?, ?)
                """,
                (
                    name,
                    color,
                    datetime.now().isoformat(),
                ),
            )

        self.db.commit()