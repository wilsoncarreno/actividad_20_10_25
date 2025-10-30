from enum import Enum


class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Status(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class Task:
    def __init__(self, id: int, title: str, priority: Priority, status: Status):
        self._id = id
        self._title = title
        self._priority = priority
        self._status = status

    @property
    def id(self) -> int:
        return self._id

    @property
    def title(self) -> str:
        return self._title

    @property
    def priority(self) -> Priority:
        return self._priority

    @property
    def status(self) -> Status:
        return self._status

    def __str__(self) -> str:
        return f"Task(id={self._id}, title='{self._title}', priority={self._priority.__class__.__name__}.{self._priority.name}, status={self._status.__class__.__name__}.{self._status.name})"