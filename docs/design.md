# Design Document

## Class Models

### Task Class
Represents a single task in the todo list.

A frozen dataclass with the following attributes:
- `id`: int - Unique identifier for the task
- `title`: str - Title/description of the task
- `priority`: Priority - Priority level (LOW, MEDIUM, HIGH)
- `status`: Status - Current status (PENDING, IN_PROGRESS, COMPLETED)

### TaskManager Class
Manages a collection of tasks with automatic ID generation.

Methods:
- `add_task(title: str, priority: Priority = MEDIUM, status: Status = PENDING) -> Task` - Add a new task and return it
- `update_task(task_id: int, **updates) -> Task` - Update an existing task using keyword arguments
- `get_by_status(status: Status) -> List[Task]` - Get all tasks with a specific status
- `get_task(task_id: int) -> Task` - Get a task by its ID

## Enums

### Priority
- LOW
- MEDIUM
- HIGH

### Status
- PENDING
- IN_PROGRESS
- COMPLETED

## Architecture

The application follows a simple layered architecture:
- **Data Layer**: Task (frozen dataclass) and TaskManager classes handle data storage and manipulation
- **Business Logic Layer**: TaskManager provides methods for task operations with automatic ID management
- **Presentation Layer**: (Future) CLI or GUI interface

## TDD Approach

This project is developed using Test-Driven Development:
1. Write failing tests first
2. Implement minimal code to pass tests
3. Refactor code while maintaining test coverage
4. Repeat for each feature

## Implementation Notes

- Task uses `dataclasses.dataclass(frozen=True)` for immutability
- TaskManager automatically generates unique IDs for new tasks
- All methods maintain 100% test coverage
- API uses keyword arguments for better readability and maintainability