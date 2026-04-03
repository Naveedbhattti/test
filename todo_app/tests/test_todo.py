"""Unit tests for the Todo List application."""

import json
import os
import tempfile
import pytest

# Point the module at a temp file so tests don't touch real data
import todo_app.todo as todo_module


@pytest.fixture(autouse=True)
def tmp_todo_file(tmp_path, monkeypatch):
    tmp_file = str(tmp_path / "todos.json")
    monkeypatch.setattr(todo_module, "TODO_FILE", tmp_file)
    yield tmp_file


# --- add_task ---

def test_add_task_basic():
    task = todo_module.add_task("Buy milk")
    assert task["id"] == 1
    assert task["title"] == "Buy milk"
    assert task["done"] is False


def test_add_task_strips_whitespace():
    task = todo_module.add_task("  Clean room  ")
    assert task["title"] == "Clean room"


def test_add_task_empty_raises():
    with pytest.raises(ValueError, match="empty"):
        todo_module.add_task("   ")


def test_add_multiple_tasks_unique_ids():
    t1 = todo_module.add_task("Task one")
    t2 = todo_module.add_task("Task two")
    assert t1["id"] != t2["id"]


# --- view_tasks ---

def test_view_tasks_empty():
    assert todo_module.view_tasks() == []


def test_view_tasks_returns_all():
    todo_module.add_task("A")
    todo_module.add_task("B")
    tasks = todo_module.view_tasks()
    assert len(tasks) == 2


# --- update_task ---

def test_update_task_title():
    task = todo_module.add_task("Old title")
    updated = todo_module.update_task(task["id"], "New title")
    assert updated["title"] == "New title"


def test_update_task_not_found():
    with pytest.raises(LookupError):
        todo_module.update_task(999, "Whatever")


def test_update_task_empty_title_raises():
    task = todo_module.add_task("Something")
    with pytest.raises(ValueError):
        todo_module.update_task(task["id"], "  ")


# --- complete_task ---

def test_complete_task():
    task = todo_module.add_task("Exercise")
    done = todo_module.complete_task(task["id"])
    assert done["done"] is True


def test_complete_task_not_found():
    with pytest.raises(LookupError):
        todo_module.complete_task(42)


# --- delete_task ---

def test_delete_task():
    task = todo_module.add_task("Temp task")
    deleted = todo_module.delete_task(task["id"])
    assert deleted["id"] == task["id"]
    assert todo_module.view_tasks() == []


def test_delete_task_not_found():
    with pytest.raises(LookupError):
        todo_module.delete_task(99)
