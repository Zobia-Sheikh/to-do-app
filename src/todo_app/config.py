"""
Configuration management for the todo application
"""
import os
from typing import Optional


class Config:
    """
    Configuration class for managing application settings
    """
    def __init__(self):
        # For future extensibility, we can add configuration options here
        self.max_description_length = 1000
        self.min_description_length = 1
        self.max_tasks_in_memory = 1000  # As per plan.md constraints

    @property
    def app_name(self) -> str:
        return "Todo App"

    @property
    def version(self) -> str:
        return "1.0.0"