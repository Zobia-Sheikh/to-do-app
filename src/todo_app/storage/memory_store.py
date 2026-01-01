"""
In-memory storage repository for tasks
"""
from typing import Dict, List, Optional
from src.todo_app.core.entities.task import Task


class MemoryStore:
    """
    In-memory task repository that handles storage operations:
    - Add task: Insert new task with unique ID
    - Get task: Retrieve task by ID
    - Update task: Modify existing task properties
    - Delete task: Remove task by ID
    - List tasks: Retrieve all tasks in the collection
    """
    def __init__(self):
        self._tasks: Dict[str, Task] = {}

    def add_task(self, task: Task) -> Task:
        """
        Insert new task with unique ID
        """
        self._tasks[task.id] = task
        return task

    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Retrieve task by ID
        """
        return self._tasks.get(task_id)

    def update_task(self, task_id: str, updated_task: Task) -> Optional[Task]:
        """
        Modify existing task properties
        """
        if task_id not in self._tasks:
            return None
        self._tasks[task_id] = updated_task
        return updated_task

    def delete_task(self, task_id: str) -> bool:
        """
        Remove task by ID
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def list_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the collection
        """
        return list(self._tasks.values())

    def clear_all(self):
        """
        Clear all tasks from the store (useful for testing)
        """
        self._tasks.clear()