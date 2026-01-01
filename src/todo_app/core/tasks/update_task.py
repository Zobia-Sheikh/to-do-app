"""
Core task for updating an existing task
"""
from src.todo_app.core.entities.task import Task
from src.todo_app.storage.memory_store import MemoryStore
from src.todo_app.core.entities.response import Response
from src.todo_app.utils.logger import logger


class UpdateTask:
    """
    Core task to update an existing todo task description
    """
    def __init__(self, store: MemoryStore):
        self.store = store

    def execute(self, task_id: str, new_description: str) -> Response:
        """
        Execute the update task operation
        """
        try:
            # Validate inputs
            if not task_id:
                return Response.error_response("Task ID is required")

            if not new_description or len(new_description.strip()) == 0:
                return Response.error_response("New description cannot be empty")

            # Get existing task
            existing_task = self.store.get_task(task_id)
            if not existing_task:
                return Response.error_response(f"Task with ID {task_id} not found")

            # Update task description
            existing_task.update_description(new_description.strip())

            # Update in store
            updated_task = self.store.update_task(task_id, existing_task)
            if not updated_task:
                return Response.error_response("Failed to update task in store")

            logger.info(f"Task updated with ID: {task_id}")

            # Return success response with updated task data
            return Response.success_response(
                f"Task updated successfully with ID: {task_id}",
                data={
                    "id": updated_task.id,
                    "description": updated_task.description,
                    "completed": updated_task.completed,
                    "created_at": updated_task.created_at
                }
            )
        except ValueError as e:
            logger.error(f"Error updating task: {str(e)}")
            return Response.error_response(f"Error updating task: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error updating task: {str(e)}")
            return Response.error_response(f"Unexpected error: {str(e)}")