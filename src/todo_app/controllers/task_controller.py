"""
Task controller for orchestrating business logic
"""
from src.todo_app.storage.memory_store import MemoryStore
from src.todo_app.core.tasks.add_task import AddTask
from src.todo_app.core.tasks.list_tasks import ListTasks
from src.todo_app.core.tasks.update_task import UpdateTask
from src.todo_app.core.tasks.delete_task import DeleteTask
from src.todo_app.core.tasks.complete_task import CompleteTask
from src.todo_app.core.entities.response import Response
from src.todo_app.utils.logger import logger


class TaskController:
    """
    Business logic orchestrator that manages task operations
    """
    def __init__(self, store: MemoryStore):
        self.store = store
        self.add_task = AddTask(store)
        self.list_tasks = ListTasks(store)
        self.update_task = UpdateTask(store)
        self.delete_task = DeleteTask(store)
        self.complete_task = CompleteTask(store)

    def add_task_execute(self, description: str) -> Response:
        """
        Execute add task operation
        """
        return self.add_task.execute(description)

    def list_tasks_execute(self) -> Response:
        """
        Execute list tasks operation
        """
        return self.list_tasks.execute()

    def update_task_execute(self, task_id: str, new_description: str) -> Response:
        """
        Execute update task operation
        """
        return self.update_task.execute(task_id, new_description)

    def delete_task_execute(self, task_id: str) -> Response:
        """
        Execute delete task operation
        """
        return self.delete_task.execute(task_id)

    def complete_task_execute(self, task_id: str) -> Response:
        """
        Execute complete task operation
        """
        return self.complete_task.execute(task_id)