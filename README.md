# Backlog Tracker

A simple command-line interface (CLI) for tracking tasks — what you need to do, what you're working on, and what you've finished. Built as a solution to the [roadmap.sh Task Tracker project](https://roadmap.sh/projects/task-tracker).

Tasks are stored in a `backlog.json` file in the current directory, using only Python's standard library (no external dependencies).

## Requirements

- Python 3

## Setup

1. Clone the repository:

   ```bash
   git clone <your-repo-url>
   cd backlog-tracker
   ```

2. No dependencies to install — the project only uses Python's standard library.

3. Run it directly with Python:

   ```bash
   python3 index.py add "Buy groceries"
   ```

   The first time you run a command, `backlog.json` will be created automatically in the current directory if it doesn't already exist.

## Creating a `task-cli` alias

To run the tool as `task-cli` instead of `python3 index.py`, add an alias to your shell config.

**zsh** (`~/.zshrc`) or **bash** (`~/.bashrc` / `~/.bash_profile`):

```bash
alias task-cli="python3 /absolute/path/to/backlog-tracker/index.py"
```

Replace `/absolute/path/to/backlog-tracker` with the actual path to this project on your machine.

Then reload your shell config:

```bash
source ~/.zshrc   # or ~/.bashrc
```

Now you can run commands from anywhere as:

```bash
task-cli add "Buy groceries"
```

> Note: since `backlog.json` is created in the *current working directory*, running `task-cli` from different folders will create/read separate task files in each location.

## Usage

```bash
# Add a new task
task-cli add "Buy groceries"
# Output: Task added successfully (ID: 1)

# Update a task's title
task-cli update 1 "Buy groceries and cook dinner"

# Delete a task
task-cli delete 1

# Mark a task as in progress or done
task-cli mark-in-progress 1
task-cli mark-done 1

# List all tasks
task-cli list

# List tasks by status
task-cli list done
task-cli list todo
task-cli list in-progress
```

## Task properties

Each task currently stores:

| Property | Description                                 |
|----------|----------------------------------------------|
| `id`     | Unique identifier for the task                |
| `title`  | Short description of the task                 |
| `status` | One of `not-started`, `in-progress`, `done`   |

## Roadmap / known limitations

- `createdAt` / `updatedAt` timestamps are not yet tracked.
- No priority field yet.
- `list` output is currently printed as raw JSON rather than a formatted table.
- Deleting a task by an ID that doesn't exist doesn't currently show an error.

## Project structure

```
backlog-tracker/
├── index.py       # CLI entry point and task logic
├── backlog.json   # Task storage (created automatically)
└── README.md
```
