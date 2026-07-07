import sys
from pathlib import Path
import json

print(sys.argv)

first_argv = sys.argv[1] if len(sys.argv) > 1 else None
second_argv = sys.argv[2] if len(sys.argv) > 2 else None
third_argv = sys.argv[3] if len(sys.argv) > 3 else None

tasks = []

if Path("backlog.json").is_file():
    with open("backlog.json", "r") as file:
        tasks = json.load(file)
else:
    with open("backlog.json", "w") as file:
        json.dump(tasks, file)

tasks_len = len(tasks) or 0 

def add_task(task, _):
    newTask = [{
        "id": tasks_len + 1,
        "description": task,
        "status": "not-started"
    }]
    all_tasks = [*tasks, *newTask]
  
    with open("backlog.json", "w") as f:
        json.dump(all_tasks, f)
    print(f"Task added successfully (ID: {newTask[0]['id']})")

def remove_task(task_id):
    print("task_id", task_id)
    
    #TODO:check if id exists first 
    
    t = [task for task in tasks if task["id"] != int(task_id)]
    with open("backlog.json", "w") as f:
        json.dump(t, f, indent=4)
        print(f"Task deleted successfully (ID: {task_id})")

def update_task(task_id, new_title):
    for task in tasks:
        if task["id"] == int(task_id):
            task["title"] = new_title
            break
    with open("backlog.json", "w") as f:
        json.dump(tasks, f, indent=4)
        print(f"Task updated successfully (ID: {task_id})")
        
def update_task_status(task_id, new_status):
    for task in tasks:
        if task["id"] == int(task_id):
            task["status"] = new_status
            break
    with open("backlog.json", "w") as f:
        json.dump(tasks, f, indent=4)
        print(f"Task status updated successfully (ID: {task_id})")
        
def list_tasks():
    filtered_tasks = []
    if second_argv == "done":
        filtered_tasks = [task for task in tasks if task["status"] == "done"]
    elif second_argv == "in-progress":
        filtered_tasks = [task for task in tasks if task["status"] == "in-progress"]
    elif second_argv == "todo":
        filtered_tasks = [task for task in tasks if task["status"] == "not-started"]
    else:
        filtered_tasks = tasks
    print(filtered_tasks)
    
def call_command(command, *args):
    if command == "add":
        print("Adding item...")
        add_task(*args)
    elif command == "delete":
        print("Deleting item...")  
        remove_task(*args)
    elif command == "list":
        print("Listing items...")
        list_tasks()
    elif command == "update":
        print("Updating item...")
        update_task(*args)
    elif command == "mark-in-progress":
        update_task_status(args[0], "in-progress")
    elif command == "mark-done":
        update_task_status(args[0], "done")
    else:
        print("Unknown command. Please use 'add', 'delete', 'list', or 'update'.")

if type(first_argv) == str:
    call_command(first_argv, second_argv, third_argv)
else:
    print("No command provided. Please use 'add', 'delete', 'list', or 'update'.")


# check the command that is coming in from the command line and then call the appropriate function based on that command.
# Should i use a class instead of functions?
# add description, createdAt, updatedAt, and priority to the task object.
# listing should list the tasks in a table format with the id, title, status, description, createdAt, updatedAt, and priority columns.