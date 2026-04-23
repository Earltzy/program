import sys
import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"

# COLORS
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"

# Load tasks
def load_tasks():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as f:
            json.dump([], f)
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)

# Save tasks
def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

# Add task
def add_task(description):
    tasks = load_tasks()
    new_id = 1 if not tasks else max(t["id"] for t in tasks) + 1

    task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": datetime.now().isoformat(),
        "updatedAt": datetime.now().isoformat()
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Task added (ID: {new_id})")

# Update task
def update_task(task_id, description):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["description"] = description
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print("✅ Task updated")
            return

    print("❌ Task not found")

# Delete task
def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]

    if len(tasks) == len(new_tasks):
        print("❌ Task not found")
    else:
        save_tasks(new_tasks)
        print("✅ Task deleted")

# Mark task
def mark_task(task_id, status):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"✅ Task marked as {status}")
            return

    print("❌ Task not found")

# List tasks
def list_tasks(filter_status=None):
    tasks = load_tasks()

    if not tasks:
        print(f"{YELLOW}No tasks found.{RESET}")
        return

    for task in tasks:
        if filter_status is None or task["status"] == filter_status:

            # color based on status
            if task["status"] == "done":
                status_color = GREEN
            elif task["status"] == "in-progress":
                status_color = YELLOW
            else:
                status_color = CYAN

            print(f"""
{BLUE}=============================={RESET}
{CYAN}ID:{RESET} {task['id']}
{CYAN}Description:{RESET} {task['description']}
{CYAN}Status:{RESET} {status_color}{task['status']}{RESET}
{CYAN}Created:{RESET} {task['createdAt']}
{CYAN}Updated:{RESET} {task['updatedAt']}
{BLUE}=============================={RESET}
""")

# MAIN CLI
def main():
    if len(sys.argv) < 2:
        print("Usage: python task_cli.py <command>")
        return

    command = sys.argv[1]

    if command == "add":
        description = " ".join(sys.argv[2:])
        add_task(description)

    elif command == "update":
        task_id = int(sys.argv[2])
        description = " ".join(sys.argv[3:])
        update_task(task_id, description)

    elif command == "delete":
        task_id = int(sys.argv[2])
        delete_task(task_id)

    elif command == "mark-in-progress":
        task_id = int(sys.argv[2])
        mark_task(task_id, "in-progress")

    elif command == "mark-done":
        task_id = int(sys.argv[2])
        mark_task(task_id, "done")

    elif command == "list":
        if len(sys.argv) == 3:
            status = sys.argv[2]
            list_tasks(status)
        else:
            list_tasks()

    else:
        print("❌ Unknown command")

if __name__ == "__main__":
    main()