"""
Core task for adding a new task
"""
from typing import Union
from src.todo_app.core.entities.task import Task
from src.todo_app.storage.memory_store import MemoryStore
from src.todo_app.core.entities.response import Response
from src.todo_app.utils.logger import logger


class AddTask:
    """
    Core task to add a new todo task to the store
    """
    def __init__(self, store: MemoryStore):
        self.store = store

    def execute(self, description: str) -> Response:
        """
        Execute the add task operation
        """
        try:
            # Validate description
            if not description or len(description.strip()) == 0:
                return Response.error_response("Task description cannot be empty")

            # Create new task
            task = Task.create(description.strip())

            # Add to store
            self.store.add_task(task)

            logger.info(f"Task added with ID: {task.id}")

            # Return success response with task data
            return Response.success_response(
                f"Task added successfully with ID: {task.id}",
                data={
                    "id": task.id,
                    "description": task.description,
                    "completed": task.completed,
                    "created_at": task.created_at
                }
            )
        except ValueError as e:
            logger.error(f"Error adding task: {str(e)}")
            return Response.error_response(f"Error adding task: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error adding task: {str(e)}")
            return Response.error_response(f"Unexpected error: {str(e)}")