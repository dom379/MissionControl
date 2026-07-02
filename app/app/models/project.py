from dataclasses import dataclass
from typing import Optional


@dataclass
class Project:
    id: Optional[int] = None

    name: str = ""

    color: str = "#3B82F6"

    created_at: Optional[str] = None

    archived: bool = False