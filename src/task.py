from enum import Enum
from dataclasses import dataclass


class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Status(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


@dataclass(frozen=True)
class Task:
    id: int
    title: str
    priority: Priority
    status: Status

    def __str__(self) -> str:
        return f"Task(id={self.id}, title='{self.title}', priority={self.priority.__class__.__name__}.{self.priority.name}, status={self.status.__class__.__name__}.{self.status.name})"