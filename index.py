import sys
from pathlib import Path
import json

print(sys.argv)

command = sys.argv[1] if len(sys.argv) > 1 else None
current_task = sys.argv[2] if len(sys.argv) > 2 else None

tasks = []

if Path("backlog.json").is_file():
    with open("backlog.json", "r") as file:
        tasks = json.load(file)
else:
    with open("backlog.json", "w") as file:
        json.dump(tasks, file)

tasks_len = len(tasks) or 0 

def add_task(task):
    newTask = [{
        "id": tasks_len + 1,
        "title": task,
        "status": "not-started"
    }]
    all_tasks = [*tasks, *newTask]
    if Path("backlog.json").is_file():
        with open("backlog.json", "w") as f:
            json.dump(all_tasks, f)
        print(f"Task added successfully (ID: {newTask[0]['id']})")
    else:
        with open("backlog.json", "a") as f:
            json.dump(newTask, f)

def remove_task(task_id):
    print("task_id", task_id)
    
    t = [task for task in tasks if task["id"] != int(task_id)]
    with open("backlog.json", "w") as f:
        json.dump(t, f)
        print(f"Task removed successfully (ID: {task_id})")
    
if command == "add":
    print("Adding item...")
    add_task(current_task)
elif command == "remove":
    print("Removing item...")
    remove_task(current_task)
elif command == "list":
    print("Listing items...")   
elif command == "update":
    print("Updating item...")
else:
    print("Unknown command. Please use 'add', 'remove', 'list', or 'update'.")

