from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from .exceptions import InvalidTaskError


# Enum restricts status to a fixed set of valid values, preventing typos
# and invalid states that plain strings would allow.
class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    DONE = "done"


# @dataclass automatically generates __init__, __repr__, and __eq__ from
# type-annotated fields, keeping data-focused models concise and readable.
@dataclass
class Task:
    id: int
    title: str
    description: str
    status: TaskStatus = TaskStatus.PENDING
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.title or not self.title.strip():
            raise InvalidTaskError("Task title cannot be empty.")
        self.title = self.title.strip()

    def mark_done(self) -> None:
        self.status = TaskStatus.DONE
