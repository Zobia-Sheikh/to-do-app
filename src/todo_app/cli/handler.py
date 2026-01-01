"""
CLI input/output handling module
"""
from typing import Any
from src.todo_app.controllers.task_controller import TaskController
from src.todo_app.core.entities.response import Response
from src.todo_app.utils.logger import logger


class CLIHandler:
    """
    Handles user input/output and forwards commands to controller
    """
    def __init__(self, controller: TaskController):
        self.controller = controller

    def handle_add(self, description: list) -> Response:
        """
        Handle the add command
        """
        if not description:
            return Response.error_response("Description is required for add command")

        description_str = ' '.join(description)
        logger.info(f"Adding task: {description_str}")
        return self.controller.add_task_execute(description_str)

    def handle_list(self) -> Response:
        """
        Handle the list command
        """
        logger.info("Listing all tasks")
        return self.controller.list_tasks_execute()

    def handle_complete(self, task_id: str) -> Response:
        """
        Handle the complete command
        """
        if not task_id:
            return Response.error_response("Task ID is required for complete command")

        logger.info(f"Completing task: {task_id}")
        return self.controller.complete_task_execute(task_id)

    def handle_update(self, task_id: str, new_description: list) -> Response:
        """
        Handle the update command
        """
        if not task_id:
            return Response.error_response("Task ID is required for update command")

        if not new_description:
            return Response.error_response("New description is required for update command")

        new_description_str = ' '.join(new_description)
        logger.info(f"Updating task {task_id} with: {new_description_str}")
        return self.controller.update_task_execute(task_id, new_description_str)

    def handle_delete(self, task_id: str) -> Response:
        """
        Handle the delete command
        """
        if not task_id:
            return Response.error_response("Task ID is required for delete command")

        logger.info(f"Deleting task: {task_id}")
        return self.controller.delete_task_execute(task_id)

    def display_response(self, response: Response) -> str:
        """
        Format and display the response to the user
        """
        if response.success:
            if response.data:
                # Format different types of data responses
                if isinstance(response.data, list):
                    # Handle list response
                    output = [response.message]
                    output.append("\nTasks:")
                    for i, task in enumerate(response.data, 1):
                        status = "X" if task['completed'] else "O"
                        output.append(f"  {i}. [{status}] {task['id']} - {task['description']}")
                    return "\n".join(output)
                elif isinstance(response.data, dict):
                    # Handle single task response
                    output = [response.message]
                    if 'id' in response.data:
                        status = "X" if response.data.get('completed', False) else "O"
                        output.append(f"  [{status}] {response.data['id']} - {response.data['description']}")
                    return "\n".join(output)
                else:
                    return f"{response.message}: {response.data}"
            else:
                return response.message
        else:
            return f"Error: {response.message}"

    def handle_command(self, args: Any) -> str:
        """
        Handle the parsed command and return formatted output
        """
        command = args.command

        if command == 'add':
            response = self.handle_add(args.description)
        elif command == 'list':
            response = self.handle_list()
        elif command == 'complete':
            response = self.handle_complete(args.task_id)
        elif command == 'update':
            response = self.handle_update(args.task_id, args.new_description)
        elif command == 'delete':
            response = self.handle_delete(args.task_id)
        else:
            return f"Unknown command: {command}"

        return self.display_response(response)