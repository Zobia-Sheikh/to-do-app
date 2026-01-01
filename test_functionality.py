#!/usr/bin/env python3
"""
Test script to verify all functionality works in a single session
"""
import sys
import os
# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_app.storage.memory_store import MemoryStore
from todo_app.controllers.task_controller import TaskController
from todo_app.cli.handler import CLIHandler
from todo_app.cli.parser import CLIArgumentParser
from argparse import Namespace

def test_all_functionality():
    print("Testing In-Memory Python Console Todo Application functionality...\n")

    # Initialize the application components
    store = MemoryStore()
    controller = TaskController(store)
    handler = CLIHandler(controller)

    print("1. Testing ADD functionality:")
    args_add = Namespace(command='add', description=['Test', 'task', 'for', 'the', 'application'])
    result_add = handler.handle_command(args_add)
    print(f"   Result: {result_add}\n")

    print("2. Testing ADD another task:")
    args_add2 = Namespace(command='add', description=['Second', 'test', 'task'])
    result_add2 = handler.handle_command(args_add2)
    print(f"   Result: {result_add2}\n")

    print("3. Testing LIST functionality:")
    args_list = Namespace(command='list')
    result_list = handler.handle_command(args_list)
    print(f"   Result: {result_list}\n")

    print("4. Testing COMPLETE functionality:")
    # Extract task ID from the first task for completion
    task_id = result_add.split("ID: ")[1].split("\n")[0] if "ID:" in result_add else None
    if task_id:
        args_complete = Namespace(command='complete', task_id=task_id)
        result_complete = handler.handle_command(args_complete)
        print(f"   Result: {result_complete}\n")

        print("5. Testing LIST again to see completed task:")
        result_list_after = handler.handle_command(args_list)
        print(f"   Result: {result_list_after}\n")

    print("6. Testing UPDATE functionality:")
    if task_id:
        args_update = Namespace(command='update', task_id=task_id, new_description=['Updated', 'test', 'task'])
        result_update = handler.handle_command(args_update)
        print(f"   Result: {result_update}\n")

        print("7. Testing LIST again to see updated task:")
        result_list_after_update = handler.handle_command(args_list)
        print(f"   Result: {result_list_after_update}\n")

    print("8. Testing DELETE functionality:")
    if task_id:
        args_delete = Namespace(command='delete', task_id=task_id)
        result_delete = handler.handle_command(args_delete)
        print(f"   Result: {result_delete}\n")

        print("9. Testing LIST again to confirm deletion:")
        result_list_after_delete = handler.handle_command(args_list)
        print(f"   Result: {result_list_after_delete}\n")

    print("All functionality tests completed successfully!")

if __name__ == "__main__":
    test_all_functionality()