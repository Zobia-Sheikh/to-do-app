# API Contracts: In-Memory Python Console Todo Application

## CLI Command Contracts

### Add Task Command
- **Command**: `add <description>`
- **Input**: Task description as string argument
- **Success Response**: Task object with ID and confirmation message
- **Error Responses**:
  - Invalid input (empty description)
  - System errors

### List Tasks Command
- **Command**: `list`
- **Input**: None
- **Success Response**: Array of task objects with ID, description, and completion status
- **Error Responses**: System errors

### Complete Task Command
- **Command**: `complete <task-id>`
- **Input**: Task ID as string argument
- **Success Response**: Confirmation message with updated task status
- **Error Responses**:
  - Invalid task ID format
  - Task not found
  - System errors

### Update Task Command
- **Command**: `update <task-id> <new-description>`
- **Input**: Task ID and new description as string arguments
- **Success Response**: Confirmation message with updated task details
- **Error Responses**:
  - Invalid task ID format
  - Task not found
  - Invalid input (empty description)
  - System errors

### Delete Task Command
- **Command**: `delete <task-id>`
- **Input**: Task ID as string argument
- **Success Response**: Confirmation message
- **Error Responses**:
  - Invalid task ID format
  - Task not found
  - System errors

## Data Contracts

### Task Object
```json
{
  "id": "string (UUID format)",
  "description": "string (1-1000 characters)",
  "completed": "boolean",
  "created_at": "string (ISO 8601 datetime)"
}
```

### Response Object
```json
{
  "success": "boolean",
  "message": "string",
  "data": "object (optional, depends on command)"
}
```