"""
Base response structure for the todo application
"""
from typing import Any, Optional
from dataclasses import dataclass


@dataclass
class Response:
    """
    Response object with structure:
    {
      "success": "boolean",
      "message": "string",
      "data": "object (optional, depends on command)"
    }
    """
    success: bool
    message: str
    data: Optional[Any] = None

    def to_dict(self) -> dict:
        """
        Convert response to dictionary format
        """
        result = {
            "success": self.success,
            "message": self.message
        }
        if self.data is not None:
            result["data"] = self.data
        return result

    @classmethod
    def success_response(cls, message: str, data: Optional[Any] = None) -> 'Response':
        """
        Create a successful response
        """
        return cls(success=True, message=message, data=data)

    @classmethod
    def error_response(cls, message: str, data: Optional[Any] = None) -> 'Response':
        """
        Create an error response
        """
        return cls(success=False, message=message, data=data)