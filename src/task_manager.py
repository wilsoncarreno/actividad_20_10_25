from typing import List, Dict, Any
from src.task import Task, Priority, Status


class TaskManager:
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    @property
    def tasks(self) -> List[Task]:
        return self._tasks.copy()

    def add_task(self, title: str, priority: Priority = Priority.MEDIUM, status: Status = Status.PENDING) -> Task:
        """Add a new task to the manager and return it"""
        task = Task(id=self._next_id, title=title, priority=priority, status=status)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def update_task(self, task_id: int, **updates) -> Task:
        """Update an existing task and return the updated task"""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                # Create updated task with new values
                updated_task = Task(
                    id=task.id,
                    title=updates.get('title', task.title),
                    priority=updates.get('priority', task.priority),
                    status=updates.get('status', task.status)
                )
                self._tasks[i] = updated_task
                return updated_task
        raise ValueError(f"Task with id {task_id} not found")

    def get_by_status(self, status: Status) -> List[Task]:
        """Get all tasks with the specified status"""
        return [task for task in self._tasks if task.status == status]

    def get_task(self, task_id: int) -> Task:
        """Get a task by its ID"""
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with id {task_id} not found")