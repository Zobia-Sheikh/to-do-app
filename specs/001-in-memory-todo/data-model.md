# Data Model: In-Memory Python Console Todo Application

## Task Entity

**Fields**:
- `id` (string): Unique identifier for the task, generated using UUID
- `description` (string): The text content of the task
- `completed` (boolean): Status indicating whether the task is completed
- `created_at` (datetime): Timestamp when the task was created

**Validation Rules**:
- `id`: Must be a valid UUID string format
- `description`: Required field, minimum 1 character, maximum 1000 characters
- `completed`: Boolean value only (true/false)
- `created_at`: ISO 8601 formatted datetime string

**State Transitions**:
- New task: `completed = false`
- Task completion: `completed` changes from `false` to `true`
- Task un-completion: `completed` changes from `true` to `false` (if supported)

## Task Collection

**Structure**: Dictionary/Map with UUID strings as keys and Task objects as values

**Operations**:
- Add task: Insert new task with unique ID
- Get task: Retrieve task by ID
- Update task: Modify existing task properties
- Delete task: Remove task by ID
- List tasks: Retrieve all tasks in the collection

## CLI Command Model

**Fields**:
- `command` (string): The main command (add, list, update, delete, complete)
- `arguments` (list): List of command arguments
- `options` (dict): Command-specific options

**Validation Rules**:
- `command`: Must be one of the supported commands
- `arguments`: Required arguments must be present for each command type
- `options`: Valid options for the specific command