"""
Core task for listing all tasks
"""
from typing import List
from src.todo_app.core.entities.task import Task
from src.todo_app.storage.memory_store import MemoryStore
from src.todo_app.core.entities.response import Response
from src.todo_app.utils.logger import logger


class ListTasks:
    """
    Core task to list all existing todo tasks
    """
    def __init__(self, store: MemoryStore):
        self.store = store

    def execute(self) -> Response:
        """
        Execute the list tasks operation
        """
        try:
            # Get all tasks from store
            tasks = self.store.list_tasks()

            # Format tasks for response
            formatted_tasks = []
            for task in tasks:
                formatted_tasks.append({
                    "id": task.id,
                    "description": task.description,
                    "completed": task.completed,
                    "created_at": task.created_at
                })

            logger.info(f"Listed {len(tasks)} tasks")

            # Return success response with tasks data
            return Response.success_response(
                f"Successfully retrieved {len(tasks)} tasks",
                data=formatted_tasks
            )
        except Exception as e:
            logger.error(f"Error listing tasks: {str(e)}")
            return Response.error_response(f"Error listing tasks: {str(e)}")