from typing import List, Tuple, Optional
from src.todo.models.task import Task, create_task


class TaskManager:
    """
    Manages the lifecycle of Task entities.

    Responsibilities:
    - Handles creation, retrieval, updating, and deletion of tasks
    - Maintains separation between completed and incomplete tasks
    - Generates unique IDs for new tasks
    """

    def __init__(self):
        """Initialize the TaskManager with empty lists and ID counter."""
        self.incomplete_tasks: List[Task] = []
        self.completed_tasks: List[Task] = []
        self._next_id: int = 1

    def _get_next_id(self) -> int:
        """Generate and return the next available task ID."""
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def _find_task(self, task_id: int) -> Tuple[Optional[Task], Optional[List[Task]], int]:
        """
        Find a task by ID in both completed and incomplete lists.

        Args:
            task_id (int): The ID of the task to find

        Returns:
            Tuple of (Task, List containing the task, index in the list)
            Returns (None, None, -1) if task not found
        """
        # Search in incomplete tasks
        for i, task in enumerate(self.incomplete_tasks):
            if task.id == task_id:
                return task, self.incomplete_tasks, i

        # Search in completed tasks
        for i, task in enumerate(self.completed_tasks):
            if task.id == task_id:
                return task, self.completed_tasks, i

        # Task not found
        return None, None, -1

    def add_task(self, title: str, description: str) -> int:
        """
        Create a new task and return its ID.

        Args:
            title (str): Title of the task
            description (str): Description of the task

        Returns:
            int: The ID of the newly created task
        """
        task_id = self._get_next_id()
        task = create_task(title, description, task_id)

        if task is not None:
            self.incomplete_tasks.append(task)
            return task.id
        else:
            # If task creation failed, decrement the ID counter
            self._next_id -= 1
            return -1  # Return -1 to indicate failure

    def list_tasks(self) -> Tuple[List[Task], List[Task]]:
        """
        Return all tasks separated by completion status.

        Returns:
            Tuple of (incomplete_tasks, completed_tasks)
        """
        return self.incomplete_tasks.copy(), self.completed_tasks.copy()

    def update_task(self, task_id: int, title: str, description: str) -> bool:
        """
        Update task details if task exists.

        Args:
            task_id (int): ID of the task to update
            title (str): New title for the task
            description (str): New description for the task

        Returns:
            bool: True if update was successful, False otherwise
        """
        task, task_list, index = self._find_task(task_id)

        if task is not None:
            try:
                task.update_details(title, description)
                return True
            except ValueError:
                # If validation fails during update, return False
                return False

        return False  # Task not found

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task if it exists.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if deletion was successful, False otherwise
        """
        task, task_list, index = self._find_task(task_id)

        if task is not None and task_list is not None:
            task_list.pop(index)
            return True

        return False  # Task not found

    def mark_complete(self, task_id: int) -> bool:
        """
        Move a task from incomplete to completed list.

        Args:
            task_id (int): ID of the task to mark as complete

        Returns:
            bool: True if operation was successful, False otherwise
        """
        task, task_list, index = self._find_task(task_id)

        if task is not None and task_list is self.incomplete_tasks:
            # Remove from incomplete list
            task = task_list.pop(index)
            # Mark as complete
            task.mark_complete()
            # Add to completed list
            self.completed_tasks.append(task)
            return True
        elif task is not None and task_list is self.completed_tasks:
            # Task is already completed
            task.mark_complete()
            return True

        return False  # Task not found

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Move a task from completed to incomplete list.

        Args:
            task_id (int): ID of the task to mark as incomplete

        Returns:
            bool: True if operation was successful, False otherwise
        """
        task, task_list, index = self._find_task(task_id)

        if task is not None and task_list is self.completed_tasks:
            # Remove from completed list
            task = task_list.pop(index)
            # Mark as incomplete
            task.mark_incomplete()
            # Add to incomplete list
            self.incomplete_tasks.append(task)
            return True
        elif task is not None and task_list is self.incomplete_tasks:
            # Task is already incomplete
            task.mark_incomplete()
            return True

        return False  # Task not found