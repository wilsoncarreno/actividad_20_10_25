import pytest
from src.task_manager import TaskManager
from src.task import Task, Priority, Status


class TestTaskManager:
    def test_add_task(self):
        """Test that a task can be added to the manager"""
        manager = TaskManager()
        task = Task(id=1, title="Test Task", priority=Priority.MEDIUM, status=Status.PENDING)
        manager.add_task(task)

        # Check that task was added (we'll need to implement a way to access tasks)
        assert len(manager.tasks) == 1
        assert manager.tasks[0] == task

    def test_update_task(self):
        """Test that a task can be updated"""
        manager = TaskManager()
        task = Task(id=1, title="Test Task", priority=Priority.MEDIUM, status=Status.PENDING)
        manager.add_task(task)

        # Update the task
        updates = {"status": Status.IN_PROGRESS, "title": "Updated Task"}
        updated_task = manager.update_task(1, updates)

        assert updated_task.status == Status.IN_PROGRESS
        assert updated_task.title == "Updated Task"
        assert updated_task.id == 1
        assert updated_task.priority == Priority.MEDIUM

    def test_update_nonexistent_task(self):
        """Test updating a task that doesn't exist raises an error"""
        manager = TaskManager()
        with pytest.raises(ValueError):
            manager.update_task(999, {"status": Status.COMPLETED})

    def test_get_by_status(self):
        """Test filtering tasks by status"""
        manager = TaskManager()

        task1 = Task(id=1, title="Task 1", priority=Priority.HIGH, status=Status.PENDING)
        task2 = Task(id=2, title="Task 2", priority=Priority.MEDIUM, status=Status.IN_PROGRESS)
        task3 = Task(id=3, title="Task 3", priority=Priority.LOW, status=Status.PENDING)

        manager.add_task(task1)
        manager.add_task(task2)
        manager.add_task(task3)

        pending_tasks = manager.get_by_status(Status.PENDING)
        assert len(pending_tasks) == 2
        assert task1 in pending_tasks
        assert task3 in pending_tasks

        in_progress_tasks = manager.get_by_status(Status.IN_PROGRESS)
        assert len(in_progress_tasks) == 1
        assert task2 in in_progress_tasks

    def test_get_by_status_no_matches(self):
        """Test filtering by status when no tasks match"""
        manager = TaskManager()
        task = Task(id=1, title="Task", priority=Priority.MEDIUM, status=Status.PENDING)
        manager.add_task(task)

        completed_tasks = manager.get_by_status(Status.COMPLETED)
        assert len(completed_tasks) == 0