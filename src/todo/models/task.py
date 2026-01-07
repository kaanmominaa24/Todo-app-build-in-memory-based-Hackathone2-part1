from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with an ID, title, description, and completion status.
    
    Attributes:
        id (int): Auto-incrementing unique identifier for the task
        title (str): Title of the task (required, non-empty)
        description (str): Detailed description of the task (required, can be empty string)
        completed (bool): Status indicating if the task is completed (default: False)
    """
    id: int
    title: str
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError(f"Task ID must be a positive integer, got {self.id}")
        
        if not isinstance(self.title, str) or not self.title.strip():
            raise ValueError(f"Task title must be a non-empty string, got {self.title}")
        
        if not isinstance(self.description, str):
            raise ValueError(f"Task description must be a string, got {self.description}")
        
        if not isinstance(self.completed, bool):
            raise ValueError(f"Task completed status must be a boolean, got {self.completed}")

    def update_details(self, title: str = None, description: str = None) -> None:
        """
        Update the task details.
        
        Args:
            title (str, optional): New title for the task
            description (str, optional): New description for the task
        """
        if title is not None:
            if not isinstance(title, str) or not title.strip():
                raise ValueError(f"Task title must be a non-empty string, got {title}")
            self.title = title
        
        if description is not None:
            if not isinstance(description, str):
                raise ValueError(f"Task description must be a string, got {description}")
            self.description = description

    def mark_complete(self) -> None:
        """Mark the task as complete."""
        self.completed = True

    def mark_incomplete(self) -> None:
        """Mark the task as incomplete."""
        self.completed = False

    def __str__(self) -> str:
        """Return a string representation of the task."""
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}. {self.title} - {self.description}"

    def __repr__(self) -> str:
        """Return a detailed string representation of the task."""
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"


def create_task(title: str, description: str, task_id: int) -> Optional[Task]:
    """
    Create a new task with validation.

    Args:
        title (str): Title of the task
        description (str): Description of the task
        task_id (int): ID for the task

    Returns:
        Task: A new Task instance if validation passes
        None: If validation fails
    """
    try:
        return Task(id=task_id, title=title, description=description)
    except ValueError as e:
        print(f"Error creating task: {e}")
        return None


def validate_task_properties(title: str, description: str) -> bool:
    """
    Validate task properties.

    Args:
        title (str): Title to validate
        description (str): Description to validate

    Returns:
        bool: True if validation passes, False otherwise
    """
    try:
        # This will trigger validation in __post_init__
        Task(id=1, title=title, description=description)
        return True
    except ValueError:
        return False