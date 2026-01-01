# In-Memory Python Console Todo Application

A command-line todo application that operates fully in memory, built as part of Phase I of the AI-Native Task System evolution.

## Features

- Add new todo tasks
- View all tasks
- Update existing tasks
- Delete tasks
- Mark tasks as completed
- All data stored in memory (no database, no file persistence)

## Prerequisites

- Python 3.13+

## Installation

No installation required - the application runs directly from the source code.

## Usage

Run the application using the following commands:

### Add a new task
```bash
python main.py add "Your task description here"
```

### List all tasks
```bash
python main.py list
```

### Complete a task
```bash
python main.py complete <task-id>
```

### Update a task
```bash
python main.py update <task-id> "Updated task description"
```

### Delete a task
```bash
python main.py delete <task-id>
```

### Get help
```bash
python main.py --help
```

## Architecture

The application follows a clean architecture pattern with the following layers:

- **Entry Point**: `main.py` - Bootstraps application and starts CLI loop
- **CLI Layer**: Handles user input/output and displays responses
- **Controller Layer**: Parses commands and orchestrates core tasks
- **Core Task Layer**: Represents use-cases with one core task per user intent
- **Domain Model**: Task entity with id, description, completed status, and creation timestamp
- **Memory Store**: In-memory task repository for storage operations

## Design Principles

- **Spec-driven development**: Built according to detailed specifications
- **Progressive architecture**: Starting with in-memory console app as Phase I
- **Deterministic behavior**: CLI commands have predictable, consistent behavior
- **Observability**: Proper error handling and user feedback
- **Production-readiness**: Clean architecture that can be extended later

## Data Model

### Task Entity
- `id` (string): Unique identifier generated using UUID
- `description` (string): The text content of the task (1-1000 characters)
- `completed` (boolean): Status indicating whether the task is completed
- `created_at` (string): ISO 8601 formatted datetime string when task was created

## Limitations

- Data is stored only in memory and does not persist between application runs
- Single-user application
- No authentication or user accounts

## Future Phases

This application serves as Phase I of a larger system that will eventually evolve to include:
- Persistent storage
- Web UI
- Authentication
- AI-powered features
- Cloud deployment