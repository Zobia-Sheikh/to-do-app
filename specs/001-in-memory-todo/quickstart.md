# Quickstart: In-Memory Python Console Todo Application

## Getting Started

1. **Prerequisites**: Python 3.13+ installed on your system
2. **Clone the repository**: `git clone <repo-url>` (or create project structure)
3. **Navigate to project**: `cd <project-root>`

## Running the Application

The todo application can be run directly from the command line:

```bash
python src/todo_app/main.py
```

## CLI Commands

### Add a new task
```bash
python src/todo_app/main.py add "Buy groceries"
```

### List all tasks
```bash
python src/todo_app/main.py list
```

### Complete a task
```bash
python src/todo_app/main.py complete <task-id>
```

### Update a task
```bash
python src/todo_app/main.py update <task-id> "Updated task description"
```

### Delete a task
```bash
python src/todo_app/main.py delete <task-id>
```

## Example Usage

```bash
# Add tasks
python src/todo_app/main.py add "Complete project documentation"
python src/todo_app/main.py add "Review code changes"

# List all tasks
python src/todo_app/main.py list

# Complete a task (use the ID shown in the list)
python src/todo_app/main.py complete 123e4567-e89b-12d3-a456-426614174000

# Update a task
python src/todo_app/main.py update 123e4567-e89b-12d3-a456-426614174000 "Review and approve code changes"
```

## Expected Output

- **Add command**: Confirms task added with its ID
- **List command**: Shows all tasks with their IDs, descriptions, and completion status
- **Complete command**: Confirms task completion
- **Update command**: Confirms task update
- **Delete command**: Confirms task deletion

## Troubleshooting

- If you get "command not found" errors, ensure you're in the project root directory
- If Python version is incompatible, ensure Python 3.13+ is installed
- If you get import errors, check that all required modules are available