"""
Core task for completing a task
"""
from src.todo_app.core.entities.task import Task
from src.todo_app.storage.memory_store import MemoryStore
from src.todo_app.core.entities.response import Response
from src.todo_app.utils.logger import logger


class CompleteTask:
    """
    Core task to mark a task as completed
    """
    def __init__(self, store: MemoryStore):
        self.store = store

    def execute(self, task_id: str) -> Response:
        """
        Execute the complete task operation
        """
        try:
            # Validate input
            if not task_id:
                return Response.error_response("Task ID is required")

            # Get existing task
            existing_task = self.store.get_task(task_id)
            if not existing_task:
                return Response.error_response(f"Task with ID {task_id} not found")

            # Mark task as completed
            existing_task.complete()

            # Update in store
            updated_task = self.store.update_task(task_id, existing_task)
            if not updated_task:
                return Response.error_response("Failed to update task in store")

            logger.info(f"Task completed with ID: {task_id}")

            # Return success response with updated task data
            return Response.success_response(
                f"Task with ID {task_id} marked as completed",
                data={
                    "id": updated_task.id,
                    "description": updated_task.description,
                    "completed": updated_task.completed,
                    "created_at": updated_task.created_at
                }
            )
        except Exception as e:
            logger.error(f"Unexpected error completing task: {str(e)}")
            return Response.error_response(f"Unexpected error: {str(e)}")