"""
Core task for deleting a task
"""
from src.todo_app.storage.memory_store import MemoryStore
from src.todo_app.core.entities.response import Response
from src.todo_app.utils.logger import logger


class DeleteTask:
    """
    Core task to delete an existing todo task
    """
    def __init__(self, store: MemoryStore):
        self.store = store

    def execute(self, task_id: str) -> Response:
        """
        Execute the delete task operation
        """
        try:
            # Validate input
            if not task_id:
                return Response.error_response("Task ID is required")

            # Attempt to delete task
            success = self.store.delete_task(task_id)
            if not success:
                return Response.error_response(f"Task with ID {task_id} not found")

            logger.info(f"Task deleted with ID: {task_id}")

            # Return success response
            return Response.success_response(f"Task with ID {task_id} deleted successfully")
        except Exception as e:
            logger.error(f"Unexpected error deleting task: {str(e)}")
            return Response.error_response(f"Unexpected error: {str(e)}")