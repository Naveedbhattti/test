#!/usr/bin/env python3
"""
Simple command-line Todo List App
"""

import json
import os

TODO_FILE = "todos.json"


def load_todos():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as f:
            return json.load(f)
    return []


def save_todos(todos):
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f, indent=2)


def add_todo(title):
    todos = load_todos()
    todo = {"id": len(todos) + 1, "title": title, "done": False}
    todos.append(todo)
    save_todos(todos)
    print(f"✅ Added: {title}")


def list_todos():
    todos = load_todos()
    if not todos:
        print("No todos yet! Add one with: python todo.py add <task>")
        return
    print("\n📋 Your Todos:\n")
    for todo in todos:
        status = "✔" if todo["done"] else "○"
        print(f"  [{status}] {todo['id']}. {todo['title']}")
    print()


def complete_todo(todo_id):
    todos = load_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = True
            save_todos(todos)
            print(f"🎉 Completed: {todo['title']}")
            return
    print(f"❌ Todo #{todo_id} not found.")


def delete_todo(todo_id):
    todos = load_todos()
    new_todos = [t for t in todos if t["id"] != todo_id]
    if len(new_todos) == len(todos):
        print(f"❌ Todo #{todo_id} not found.")
        return
    save_todos(new_todos)
    print(f"🗑️  Deleted todo #{todo_id}")


def print_help():
    print("""
Usage:
  python todo.py add <task>       Add a new todo
  python todo.py list             List all todos
  python todo.py done <id>        Mark a todo as complete
  python todo.py delete <id>      Delete a todo
  python todo.py help             Show this help message
""")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        list_todos()
    elif sys.argv[1] == "add" and len(sys.argv) > 2:
        add_todo(" ".join(sys.argv[2:]))
    elif sys.argv[1] == "list":
        list_todos()
    elif sys.argv[1] == "done" and len(sys.argv) > 2:
        complete_todo(int(sys.argv[2]))
    elif sys.argv[1] == "delete" and len(sys.argv) > 2:
        delete_todo(int(sys.argv[2]))
    else:
        print_help()
