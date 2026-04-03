# Todo List App

A modular command-line todo list app written in Python. Supports adding, viewing, updating, and deleting tasks with basic input validation.

## Usage

```bash
python todo_app/todo.py add "Buy groceries"
python todo_app/todo.py list
python todo_app/todo.py update 1 "Buy groceries and milk"
python todo_app/todo.py done 1
python todo_app/todo.py delete 1
```

## Commands

| Command | Description |
|---------|-------------|
| `add <title>` | Add a new task |
| `list` | List all tasks |
| `update <id> <title>` | Update a task's title |
| `done <id>` | Mark a task as complete |
| `delete <id>` | Delete a task |
| `help` | Show help message |

## Structure

```
todo_app/
├── todo.py          # Main app (storage, CRUD, CLI)
├── __init__.py
└── tests/
    └── test_todo.py # Unit tests (pytest)
```

## Running Tests

```bash
pip install pytest
pytest todo_app/tests/
```
