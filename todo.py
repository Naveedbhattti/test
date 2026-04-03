"""
To-Do List Application in Python
Task: 86ex4uqdt - Create a To-Do List in Python from slack
"""

import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"


def load_tasks():
    """Load tasks from file if it exists."""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    """Save tasks to file for persistence."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(tasks, title):
    """Add a new task to the list."""
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Task added: '{title}'")


def view_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("📭 No tasks found. Add some tasks to get started!")
        return

    print("\n📋 Your To-Do List:")
    print("-" * 50)
    for task in tasks:
        status = "✅" if task["completed"] else "⬜"
        print(f"  [{task['id']}] {status} {task['title']}")
        print(f"       Created: {task['created_at']}")
    print("-" * 50)
    total = len(tasks)
    done = sum(1 for t in tasks if t["completed"])
    print(f"  Total: {total} | Completed: {done} | Pending: {total - done}\n")


def mark_complete(tasks, task_id):
    """Mark a task as completed by ID."""
    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                print(f"ℹ️  Task [{task_id}] is already completed.")
            else:
                task["completed"] = True
                save_tasks(tasks)
                print(f"✅ Task [{task_id}] marked as completed: '{task['title']}'")
            return
    print(f"❌ Task [{task_id}] not found.")


def delete_task(tasks, task_id):
    """Delete a task by ID."""
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            removed = tasks.pop(i)
            # Re-index remaining tasks
            for idx, t in enumerate(tasks, start=1):
                t["id"] = idx
            save_tasks(tasks)
            print(f"🗑️  Task deleted: '{removed['title']}'")
            return
    print(f"❌ Task [{task_id}] not found.")


def print_menu():
    """Print the main menu."""
    print("\n🗒️  To-Do List Manager")
    print("=" * 30)
    print("  1. Add task")
    print("  2. View all tasks")
    print("  3. Mark task as completed")
    print("  4. Delete task")
    print("  5. Exit")
    print("=" * 30)


def main():
    """Main application loop."""
    tasks = load_tasks()
    print("Welcome to your To-Do List App! 🚀")
    if tasks:
        print(f"(Loaded {len(tasks)} existing task(s) from file)")

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ").strip()
            if title:
                add_task(tasks, title)
            else:
                print("❌ Task title cannot be empty.")

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            view_tasks(tasks)
            try:
                task_id = int(input("Enter task ID to mark as completed: ").strip())
                mark_complete(tasks, task_id)
            except ValueError:
                print("❌ Please enter a valid task ID (number).")

        elif choice == "4":
            view_tasks(tasks)
            try:
                task_id = int(input("Enter task ID to delete: ").strip())
                confirm = input(f"Are you sure you want to delete task [{task_id}]? (y/n): ").strip().lower()
                if confirm == "y":
                    delete_task(tasks, task_id)
                else:
                    print("ℹ️  Deletion cancelled.")
            except ValueError:
                print("❌ Please enter a valid task ID (number).")

        elif choice == "5":
            print("👋 Goodbye! Your tasks are saved.")
            break

        else:
            print("❌ Invalid option. Please choose between 1-5.")


if __name__ == "__main__":
    main()
