"""
Task entity representing a single todo task
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import uuid


@dataclass
class Task:
    """
    Represents a single task with properties: ID (unique identifier),
    Description (text content), Status (completed/incomplete),
    CreatedAt (timestamp when task was added)
    """
    id: str
    description: str
    completed: bool = False
    created_at: str = None

    def __post_init__(self):
        # Generate ID if not provided
        if not self.id:
            self.id = str(uuid.uuid4())

        # Set creation timestamp if not provided
        if not self.created_at:
            self.created_at = datetime.now().isoformat()

        # Validate description length
        if len(self.description) < 1 or len(self.description) > 1000:
            raise ValueError("Description must be between 1 and 1000 characters")

    @classmethod
    def create(cls, description: str) -> 'Task':
        """
        Create a new task with default values
        """
        return cls(
            id=str(uuid.uuid4()),
            description=description,
            completed=False,
            created_at=datetime.now().isoformat()
        )

    def update_description(self, new_description: str):
        """
        Update the task description with validation
        """
        if len(new_description) < 1 or len(new_description) > 1000:
            raise ValueError("Description must be between 1 and 1000 characters")
        self.description = new_description

    def complete(self):
        """
        Mark the task as completed
        """
        self.completed = True

    def uncomplete(self):
        """
        Mark the task as not completed
        """
        self.completed = False