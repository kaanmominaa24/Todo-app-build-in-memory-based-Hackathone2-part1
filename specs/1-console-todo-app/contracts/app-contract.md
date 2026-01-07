# Application Contract for Console-based Todo Application

## Overview
This document defines the interface contracts for the console-based todo application. Since this is a console application without external APIs, the contracts primarily define the internal interfaces between modules.

## Module Interfaces

### 1. Task Model Contract (`/src/models/task.py`)

#### Class: Task
- **Constructor**: `Task(id: int, title: str, description: str, completed: bool = False)`
- **Properties**:
  - `id: int` - Read-only unique identifier
  - `title: str` - Read-write task title
  - `description: str` - Read-write task description
  - `completed: bool` - Read-write completion status

#### Validation
- `title` must not be empty
- `id` must be a positive integer
- `completed` defaults to False

### 2. Task Manager Contract (`/src/logic/task_manager.py`)

#### Class: TaskManager
- **Constructor**: `TaskManager()`
- **Methods**:
  - `add_task(title: str, description: str) -> int` - Creates a new task and returns its ID
  - `get_task(task_id: int) -> Optional[Task]` - Retrieves a task by its ID
  - `list_tasks() -> Tuple[List[Task], List[Task]]` - Returns (incomplete_tasks, completed_tasks)
  - `update_task(task_id: int, title: str, description: str) -> bool` - Updates task details, returns success status
  - `delete_task(task_id: int) -> bool` - Removes a task, returns success status
  - `mark_complete(task_id: int) -> bool` - Marks a task as complete, returns success status
  - `mark_incomplete(task_id: int) -> bool` - Marks a task as incomplete, returns success status

#### Guarantees
- All task IDs are unique within a session
- Task operations are atomic
- Invalid operations return False without side effects

### 3. UI Contract (`/src/ui/console_ui.py`)

#### Class: ConsoleUI
- **Constructor**: `ConsoleUI(task_manager: TaskManager)`
- **Methods**:
  - `run() -> None` - Main application loop
  - `display_menu() -> None` - Shows the main menu options
  - `handle_add_task() -> None` - Handles adding a new task
  - `handle_list_tasks() -> None` - Handles listing all tasks
  - `handle_update_task() -> None` - Handles updating a task
  - `handle_delete_task() -> None` - Handles deleting a task
  - `handle_mark_task() -> None` - Handles marking a task as complete/incomplete

#### Guarantees
- All user inputs are validated before processing
- Error messages are displayed to the user
- Invalid inputs don't crash the application
- After error handling, the application returns to the main menu

## Error Handling Contract
- All modules handle their own errors appropriately
- UI layer catches exceptions from business logic and displays user-friendly messages
- Invalid inputs are handled gracefully with appropriate feedback