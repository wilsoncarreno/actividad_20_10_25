import pytest
from src.task import Task, Priority, Status


class TestTask:
    def test_task_creation(self):
        """Test that a task can be created with all required attributes"""
        task = Task(id=1, title="Test Task", priority=Priority.MEDIUM, status=Status.PENDING)
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.priority == Priority.MEDIUM
        assert task.status == Status.PENDING

    def test_task_attributes_are_immutable(self):
        """Test that task attributes cannot be changed after creation"""
        task = Task(id=1, title="Test Task", priority=Priority.MEDIUM, status=Status.PENDING)
        with pytest.raises(AttributeError):
            task.title = "New Title"

    def test_task_string_representation(self):
        """Test that task has a proper string representation"""
        task = Task(id=1, title="Test Task", priority=Priority.HIGH, status=Status.IN_PROGRESS)
        expected = "Task(id=1, title='Test Task', priority=Priority.HIGH, status=Status.IN_PROGRESS)"
        assert str(task) == expected