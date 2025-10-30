from typing import List
from src.task import Task, Status


class TaskManager:
    def __init__(self):
        self._tasks: List[Task] = []

    @property
    def tasks(self) -> List[Task]:
        return self._tasks.copy()

    def add_task(self, task: Task) -> None:
        """Add a new task to the manager"""
        self._tasks.append(task)

    def update_task(self, task_id: int, updates: dict) -> Task:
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