import pytest
from src.task_manager import TaskManager
from src.task import Task, Priority, Status


class TestTaskManager:
    def test_add_task(self):
        """Test that a task can be added to the manager"""
        manager = TaskManager()
        task = manager.add_task("Test Task", Priority.MEDIUM, Status.PENDING)

        # Check that task was added (we'll need to implement a way to access tasks)
        assert len(manager.tasks) == 1
        assert manager.tasks[0] == task

    def test_add_task_default_values(self):
        """Test that add_task uses default values when not specified"""
        manager = TaskManager()
        task = manager.add_task("Simple Task")

        assert task.title == "Simple Task"
        assert task.priority == Priority.MEDIUM
        assert task.status == Status.PENDING

    def test_update_task(self):
        """Test that a task can be updated"""
        manager = TaskManager()
        task = manager.add_task("Test Task", Priority.MEDIUM, Status.PENDING)

        # Update the task
        updated_task = manager.update_task(task.id, status=Status.IN_PROGRESS, title="Updated Task")

        assert updated_task.status == Status.IN_PROGRESS
        assert updated_task.title == "Updated Task"
        assert updated_task.id == task.id
        assert updated_task.priority == Priority.MEDIUM

    def test_update_nonexistent_task(self):
        """Test updating a task that doesn't exist raises an error"""
        manager = TaskManager()
        with pytest.raises(ValueError):
            manager.update_task(999, status=Status.COMPLETED)

    def test_get_by_status(self):
        """Test filtering tasks by status"""
        manager = TaskManager()

        task1 = manager.add_task("Task 1", Priority.HIGH, Status.PENDING)
        task2 = manager.add_task("Task 2", Priority.MEDIUM, Status.IN_PROGRESS)
        task3 = manager.add_task("Task 3", Priority.LOW, Status.PENDING)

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
        task = manager.add_task("Task", Priority.MEDIUM, Status.PENDING)
        manager.add_task(task)

        completed_tasks = manager.get_by_status(Status.COMPLETED)
        assert len(completed_tasks) == 0

    def test_get_task(self):
        """Test getting a task by ID"""
        manager = TaskManager()
        task = manager.add_task("Test Task")

        retrieved_task = manager.get_task(task.id)
        assert retrieved_task == task

    def test_get_task_not_found(self):
        """Test getting a non-existent task raises an error"""
        manager = TaskManager()
        with pytest.raises(ValueError):
            manager.get_task(999)