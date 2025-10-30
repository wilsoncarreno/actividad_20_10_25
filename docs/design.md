# Design Document

## Class Models

### Task Class
Represents a single task in the todo list.

Attributes:
- `id`: int - Unique identifier for the task
- `title`: str - Title/description of the task
- `priority`: Enum - Priority level (LOW, MEDIUM, HIGH)
- `status`: Enum - Current status (PENDING, IN_PROGRESS, COMPLETED)

### TaskManager Class
Manages a collection of tasks.

Methods:
- `add_task(task: Task)` - Add a new task to the collection
- `update_task(task_id: int, updates: dict)` - Update an existing task
- `get_by_status(status: Enum)` - Get all tasks with a specific status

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
- **Data Layer**: Task and TaskManager classes handle data storage and manipulation
- **Business Logic Layer**: TaskManager provides methods for task operations
- **Presentation Layer**: (Future) CLI or GUI interface

## TDD Approach

This project is developed using Test-Driven Development:
1. Write failing tests first
2. Implement minimal code to pass tests
3. Refactor code while maintaining test coverage
4. Repeat for each feature