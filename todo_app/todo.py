#!/usr/bin/env python3
"""
Todo List Application
A simple, modular CLI app to manage tasks (add, view, update, delete).
"""

import json
import os
from typing import List, Optional

TODO_FILE = os.path.join(os.path.dirname(__file__), "todos.json")


# ---------------------------------------------------------------------------
# Storage
# ---------------------------------------------------------------------------

def load_tasks() -> List[dict]:
    """Load tasks from the JSON file. Returns an empty list if not found."""
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks: List[dict]) -> None:
    """Persist tasks to the JSON file."""
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def next_id(tasks: List[dict]) -> int:
    """Generate the next unique task ID."""
    return max((t["id"] for t in tasks), default=0) + 1


# ---------------------------------------------------------------------------
# CRUD operations
# ---------------------------------------------------------------------------

def add_task(title: str) -> dict:
    """Add a new task. Returns the created task."""
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty.")

    tasks = load_tasks()
    task = {"id": next_id(tasks), "title": title, "done": False}
    tasks.append(task)
    save_tasks(tasks)
    return task


def view_tasks() -> List[dict]:
    """Return all tasks."""
    return load_tasks()


def update_task(task_id: int, new_title: str) -> dict:
    """Update the title of an existing task. Returns the updated task."""
    new_title = new_title.strip()
    if not new_title:
        raise ValueError("Task title cannot be empty.")

    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = new_title
            save_tasks(tasks)
            return task

    raise LookupError(f"Task #{task_id} not found.")


def complete_task(task_id: int) -> dict:
    """Mark a task as done. Returns the updated task."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            return task

    raise LookupError(f"Task #{task_id} not found.")


def delete_task(task_id: int) -> dict:
    """Delete a task by ID. Returns the deleted task."""
    tasks = load_tasks()
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            removed = tasks.pop(i)
            save_tasks(tasks)
            return removed

    raise LookupError(f"Task #{task_id} not found.")


# ---------------------------------------------------------------------------
# Display helpers
# ---------------------------------------------------------------------------

def print_task(task: dict) -> None:
    status = "✔" if task["done"] else "○"
    print(f"  [{status}] {task['id']}. {task['title']}")


def print_all_tasks(tasks: List[dict]) -> None:
    if not tasks:
        print("  No tasks yet. Add one with: python todo.py add <title>")
        return
    print("\n📋 Tasks:\n")
    for task in tasks:
        print_task(task)
    print()


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def print_help() -> None:
    print("""
Usage:
  python todo.py add <title>        Add a new task
  python todo.py list               List all tasks
  python todo.py update <id> <title> Update a task's title
  python todo.py done <id>          Mark a task as complete
  python todo.py delete <id>        Delete a task
  python todo.py help               Show this help message
""")


def parse_int(value: str, label: str = "ID") -> int:
    """Parse a string as a positive integer with a friendly error."""
    try:
        n = int(value)
        if n <= 0:
            raise ValueError
        return n
    except ValueError:
        raise ValueError(f"{label} must be a positive integer, got: '{value}'")


def main(args: Optional[List[str]] = None) -> None:
    import sys
    args = args if args is not None else sys.argv[1:]

    try:
        if not args or args[0] == "list":
            print_all_tasks(view_tasks())

        elif args[0] == "add":
            if len(args) < 2:
                raise ValueError("Usage: python todo.py add <title>")
            title = " ".join(args[1:])
            task = add_task(title)
            print(f"✅ Added task #{task['id']}: {task['title']}")

        elif args[0] == "update":
            if len(args) < 3:
                raise ValueError("Usage: python todo.py update <id> <new title>")
            task_id = parse_int(args[1])
            new_title = " ".join(args[2:])
            task = update_task(task_id, new_title)
            print(f"✏️  Updated task #{task['id']}: {task['title']}")

        elif args[0] == "done":
            if len(args) < 2:
                raise ValueError("Usage: python todo.py done <id>")
            task_id = parse_int(args[1])
            task = complete_task(task_id)
            print(f"🎉 Completed task #{task['id']}: {task['title']}")

        elif args[0] == "delete":
            if len(args) < 2:
                raise ValueError("Usage: python todo.py delete <id>")
            task_id = parse_int(args[1])
            task = delete_task(task_id)
            print(f"🗑️  Deleted task #{task['id']}: {task['title']}")

        elif args[0] == "help":
            print_help()

        else:
            print(f"❌ Unknown command: '{args[0]}'")
            print_help()

    except (ValueError, LookupError) as e:
        print(f"❌ Error: {e}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
