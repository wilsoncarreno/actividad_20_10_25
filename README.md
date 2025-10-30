# Todo List Testing

A simple task management application built with Python using Test-Driven Development (TDD) approach.

## Features

- Create and manage tasks with priorities
- Track task status (pending, in progress, completed)
- Filter tasks by status

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run tests:
```bash
pytest
```

Run with coverage:
```bash
coverage run -m pytest
coverage report
```

## Development

This project follows TDD methodology:
- Red: Write failing tests
- Green: Implement minimal code to pass tests
- Refactor: Improve code without breaking tests

## Project Structure

```
todo-list-testing/
├── src/
│   ├── __init__.py
│   ├── task.py
│   └── task_manager.py
├── tests/
│   ├── test_task.py
│   └── test_manager.py
├── docs/
│   └── design.md
├── .gitignore
├── requirements.txt
└── README.md