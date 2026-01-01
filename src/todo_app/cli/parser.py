"""
CLI argument parsing module
"""
import argparse
from typing import Any


class CLIArgumentParser:
    """
    Handles CLI argument parsing for the todo application
    """
    def __init__(self):
        self.parser = self._create_parser()

    def _create_parser(self) -> argparse.ArgumentParser:
        """
        Create the main argument parser with all supported commands
        """
        parser = argparse.ArgumentParser(
            description="A simple command-line todo application",
            formatter_class=argparse.RawDescriptionHelpFormatter
        )

        subparsers = parser.add_subparsers(
            dest='command',
            help='Available commands',
            required=True
        )

        # Add command
        add_parser = subparsers.add_parser(
            'add',
            help='Add a new task'
        )
        add_parser.add_argument(
            'description',
            help='Task description',
            nargs='*'
        )

        # List command
        list_parser = subparsers.add_parser(
            'list',
            help='List all tasks'
        )

        # Complete command
        complete_parser = subparsers.add_parser(
            'complete',
            help='Mark a task as completed'
        )
        complete_parser.add_argument(
            'task_id',
            help='ID of the task to complete'
        )

        # Update command
        update_parser = subparsers.add_parser(
            'update',
            help='Update a task description'
        )
        update_parser.add_argument(
            'task_id',
            help='ID of the task to update'
        )
        update_parser.add_argument(
            'new_description',
            help='New task description',
            nargs='*'
        )

        # Delete command
        delete_parser = subparsers.add_parser(
            'delete',
            help='Delete a task'
        )
        delete_parser.add_argument(
            'task_id',
            help='ID of the task to delete'
        )

        return parser

    def parse(self, args: list) -> argparse.Namespace:
        """
        Parse command line arguments
        """
        if not args:
            self.parser.print_help()
            exit(1)
        return self.parser.parse_args(args)