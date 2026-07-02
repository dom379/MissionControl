from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    id: Optional[int] = None

    title: str = ""
    description: str = ""

    project: str = ""

    priority: str = "Normal"

    status: str = "Open"

    due_date: Optional[str] = None

    created_at: Optional[str] = None

    completed_at: Optional[str] = None