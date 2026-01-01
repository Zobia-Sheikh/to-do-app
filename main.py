#!/usr/bin/env python3
"""
Entry point for the In-Memory Python Console Todo Application
"""
import sys
import os
# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_app.storage.memory_store import MemoryStore
from todo_app.controllers.task_controller import TaskController
from todo_app.cli.handler import CLIHandler
from todo_app.cli.parser import CLIArgumentParser
from todo_app.utils.logger import logger


def main():
    """
    Main application entry point
    """
    try:
        # Initialize the application components
        store = MemoryStore()
        controller = TaskController(store)
        handler = CLIHandler(controller)
        parser = CLIArgumentParser()

        # Parse command line arguments
        if len(sys.argv) < 2:
            parser.parser.print_help()
            sys.exit(1)

        args = parser.parse(sys.argv[1:])

        # Handle the command
        result = handler.handle_command(args)

        # Print the result
        print(result)

    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Application error: {str(e)}")
        print(f"Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()