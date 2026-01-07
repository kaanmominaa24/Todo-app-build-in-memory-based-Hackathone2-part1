# Data Model for Console-based Todo Application

## Task Entity

### Fields
- `id: int` - Auto-incrementing unique identifier for the task
- `title: str` - Title of the task (required, non-empty)
- `description: str` - Detailed description of the task (required, can be empty string)
- `completed: bool` - Status indicating if the task is completed (default: False)

### Relationships
- The Task entity is contained within the TaskManager service which manages two collections:
  - `incomplete_tasks: List[Task]` - List of tasks that are not yet completed
  - `completed_tasks: List[Task]` - List of tasks that have been marked as completed

### Validation Rules
- `title` must be provided and not empty
- `description` must be provided (can be an empty string if no description is needed)
- `id` must be unique within the application session
- `completed` is a boolean value (True for completed, False for incomplete)

### State Transitions
- A task starts with `completed=False`
- When marked as complete, `completed` changes from `False` to `True`
- When marked as incomplete, `completed` changes from `True` to `False`

## TaskManager Service

### Responsibilities
- Manages the lifecycle of Task entities
- Handles creation, retrieval, updating, and deletion of tasks
- Maintains separation between completed and incomplete tasks
- Generates unique IDs for new tasks

### Methods
- `add_task(title: str, description: str) -> int` - Creates a new task and returns its ID
- `get_task(task_id: int) -> Optional[Task]` - Retrieves a task by its ID
- `list_tasks() -> Tuple[List[Task], List[Task]]` - Returns both incomplete and completed tasks
- `update_task(task_id: int, title: str, description: str) -> bool` - Updates task details, returns success status
- `delete_task(task_id: int) -> bool` - Removes a task, returns success status
- `mark_complete(task_id: int) -> bool` - Marks a task as complete, returns success status
- `mark_incomplete(task_id: int) -> bool` - Marks a task as incomplete, returns success status