# Task Breakdown: Console-based Todo Application (Phase I)

## Project Overview
**Feature**: In-memory console-based Todo application (Phase I of "The Evolution of Todo")
**Target**: Computer science students and junior developers learning spec-driven, AI-assisted software development
**Approach**: Agentic Dev Stack workflow (spec → plan → tasks → Claude Code execution)

## Task Categories

### 1. Project Setup & Configuration (TASK-001 to TASK-003)

#### TASK-001: Initialize Project Structure
- **Description**: Create the complete directory structure and initialize Python package files
- **Files to create**: 
  - `src/__init__.py`
  - `src/todo/__init__.py`
  - `src/todo/models/__init__.py`
  - `src/todo/logic/__init__.py`
  - `src/todo/ui/__init__.py`
- **Acceptance Criteria**: Directory structure matches the planned architecture with proper Python package initialization
- **Dependencies**: None
- **Priority**: High

#### TASK-002: Configure Project Tooling
- **Description**: Set up pyproject.toml with project metadata, dependencies, and tool configurations
- **Files to create/update**: `pyproject.toml` with UV configuration, Black formatting rules, and mypy settings
- **Acceptance Criteria**: Project can be set up with `uv sync` and code can be formatted with Black and checked with mypy
- **Dependencies**: TASK-001
- **Priority**: High

#### TASK-003: Create Documentation Files
- **Description**: Create README.md and CLAUDE.md files with setup instructions and prompt tracking
- **Files to create**: `README.md`, `CLAUDE.md`
- **Acceptance Criteria**: Documentation provides clear setup and usage instructions
- **Dependencies**: TASK-001
- **Priority**: Medium

### 2. Core Data Models (TASK-004 to TASK-006)

#### TASK-004: Implement Task Dataclass
- **Description**: Create the Task dataclass with id, title, description, and completion status
- **Files to create**: `src/todo/models/task.py`
- **Requirements**:
  - Use @dataclass decorator
  - Include validation for required fields (title, description)
  - Include id as auto-incrementing integer
  - Include completed as boolean with default False
- **Acceptance Criteria**: Task objects can be created with proper validation
- **Dependencies**: TASK-001
- **Priority**: High

#### TASK-005: Create Task Factory Functions
- **Description**: Implement helper functions for creating and validating Task objects
- **Files to update**: `src/todo/models/task.py`
- **Requirements**:
  - Function to create a new task with validation
  - Function to validate task properties
- **Acceptance Criteria**: Helper functions properly validate and create Task objects
- **Dependencies**: TASK-004
- **Priority**: Medium

#### TASK-006: Implement Task Utility Methods
- **Description**: Add utility methods to the Task class for common operations
- **Files to update**: `src/todo/models/task.py`
- **Requirements**:
  - Method to update task details
  - Method to mark task as complete/incomplete
  - String representation method
- **Acceptance Criteria**: Task objects have utility methods for common operations
- **Dependencies**: TASK-004
- **Priority**: Medium

### 3. Business Logic Layer (TASK-007 to TASK-012)

#### TASK-007: Implement TaskManager Class
- **Description**: Create the TaskManager service class to manage task lifecycle
- **Files to create**: `src/todo/logic/task_manager.py`
- **Requirements**:
  - Initialize with empty lists for completed and incomplete tasks
  - Track next available ID
- **Acceptance Criteria**: TaskManager instance can be created with proper initialization
- **Dependencies**: TASK-004
- **Priority**: High

#### TASK-008: Implement Add Task Functionality
- **Description**: Implement the add_task method to create new tasks
- **Files to update**: `src/todo/logic/task_manager.py`
- **Requirements**:
  - Accept title and description parameters
  - Generate unique ID for the new task
  - Add task to incomplete tasks list
  - Return the new task's ID
- **Acceptance Criteria**: New tasks can be added with unique IDs and proper validation
- **Dependencies**: TASK-007
- **Priority**: High

#### TASK-009: Implement List Tasks Functionality
- **Description**: Implement the list_tasks method to retrieve all tasks
- **Files to update**: `src/todo/logic/task_manager.py`
- **Requirements**:
  - Return tuple of (incomplete_tasks, completed_tasks)
  - Maintain separation between completed and incomplete tasks
- **Acceptance Criteria**: All tasks can be retrieved with proper separation by completion status
- **Dependencies**: TASK-007
- **Priority**: High

#### TASK-010: Implement Update Task Functionality
- **Description**: Implement the update_task method to modify existing tasks
- **Files to update**: `src/todo/logic/task_manager.py`
- **Requirements**:
  - Accept task_id, title, and description parameters
  - Update task details if task exists
  - Return success status (bool)
- **Acceptance Criteria**: Existing tasks can be updated with new details
- **Dependencies**: TASK-007
- **Priority**: High

#### TASK-011: Implement Delete Task Functionality
- **Description**: Implement the delete_task method to remove tasks
- **Files to update**: `src/todo/logic/task_manager.py`
- **Requirements**:
  - Accept task_id parameter
  - Remove task from appropriate list if it exists
  - Return success status (bool)
- **Acceptance Criteria**: Tasks can be removed from the system
- **Dependencies**: TASK-007
- **Priority**: High

#### TASK-012: Implement Mark Task Status Functionality
- **Description**: Implement mark_complete and mark_incomplete methods
- **Files to update**: `src/todo/logic/task_manager.py`
- **Requirements**:
  - mark_complete: Move task from incomplete to completed list
  - mark_incomplete: Move task from completed to incomplete list
  - Both return success status (bool)
- **Acceptance Criteria**: Tasks can be marked as complete/incomplete and moved between lists
- **Dependencies**: TASK-007
- **Priority**: High

### 4. User Interface Layer (TASK-013 to TASK-018)

#### TASK-013: Implement ConsoleUI Class
- **Description**: Create the ConsoleUI class to handle user interactions
- **Files to create**: `src/todo/ui/console_ui.py`
- **Requirements**:
  - Initialize with a TaskManager instance
  - Store reference to the task manager
- **Acceptance Criteria**: ConsoleUI instance can be created with a TaskManager
- **Dependencies**: TASK-007
- **Priority**: High

#### TASK-014: Implement Main Application Loop
- **Description**: Create the main run method with continuous loop
- **Files to update**: `src/todo/ui/console_ui.py`
- **Requirements**:
  - Display menu and process user input continuously
  - Exit when user selects quit option
  - Handle keyboard interrupts gracefully
- **Acceptance Criteria**: Application runs in a continuous loop until user exits
- **Dependencies**: TASK-013
- **Priority**: High

#### TASK-015: Implement Menu Display
- **Description**: Create method to display the main menu options
- **Files to update**: `src/todo/ui/console_ui.py`
- **Requirements**:
  - Show all available options with numbers
  - Clear and user-friendly formatting
- **Acceptance Criteria**: Menu is displayed clearly with all options
- **Dependencies**: TASK-013
- **Priority**: High

#### TASK-016: Implement Menu Option Handlers
- **Description**: Create methods to handle each menu option
- **Files to update**: `src/todo/ui/console_ui.py`
- **Requirements**:
  - handle_add_task: Get input and call TaskManager.add_task
  - handle_list_tasks: Call TaskManager.list_tasks and display results
  - handle_update_task: Get input and call TaskManager.update_task
  - handle_delete_task: Get input and call TaskManager.delete_task
  - handle_mark_task: Get input and call appropriate mark method
- **Acceptance Criteria**: Each menu option performs the corresponding action
- **Dependencies**: TASK-013, TASK-008, TASK-009, TASK-010, TASK-011, TASK-012
- **Priority**: High

#### TASK-017: Implement Input Validation
- **Description**: Add input validation to all UI methods
- **Files to update**: `src/todo/ui/console_ui.py`
- **Requirements**:
  - Validate numeric inputs where expected
  - Validate non-empty strings for titles/descriptions
  - Provide helpful error messages
- **Acceptance Criteria**: Invalid inputs are caught and handled gracefully
- **Dependencies**: TASK-016
- **Priority**: High

#### TASK-018: Implement Error Handling
- **Description**: Add error handling to UI methods
- **Files to update**: `src/todo/ui/console_ui.py`
- **Requirements**:
  - Catch exceptions from business logic
  - Display user-friendly error messages
  - Return to main menu after error
- **Acceptance Criteria**: Errors are handled gracefully with user feedback
- **Dependencies**: TASK-016
- **Priority**: High

### 5. Integration & Testing (TASK-019 to TASK-021)

#### TASK-019: Integrate All Components
- **Description**: Create the main entry point that connects all components
- **Files to create**: `src/todo/__main__.py` or update `src/todo/ui/console_ui.py` to serve as entry point
- **Requirements**:
  - Instantiate TaskManager
  - Instantiate ConsoleUI with TaskManager
  - Start the main application loop
- **Acceptance Criteria**: All components work together as a complete application
- **Dependencies**: TASK-013, TASK-007
- **Priority**: High

#### TASK-020: Perform Manual Testing
- **Description**: Test all functionality manually to ensure everything works
- **Activities**:
  - Add tasks with various inputs
  - List tasks and verify display
  - Update tasks and verify changes
  - Delete tasks and verify removal
  - Mark tasks as complete/incomplete and verify status changes
  - Test error conditions and validation
- **Acceptance Criteria**: All functionality works as specified in the requirements
- **Dependencies**: TASK-019
- **Priority**: High

#### TASK-021: Final Validation Against Success Criteria
- **Description**: Verify the application meets all success criteria from the specification
- **Activities**:
  - Confirm all 5 core features work (Add, List, Update, Delete, Mark Complete)
  - Verify clean architecture with separation of concerns
  - Confirm PEP8 compliance and type annotations
  - Verify in-memory storage only (no persistence)
  - Confirm console-based interactive interface
- **Acceptance Criteria**: Application meets all success criteria defined in the specification
- **Dependencies**: TASK-020
- **Priority**: High

## Task Execution Order
1. Complete all Project Setup tasks (TASK-001 to TASK-003)
2. Complete all Core Data Model tasks (TASK-004 to TASK-006)
3. Complete all Business Logic tasks (TASK-007 to TASK-012)
4. Complete all User Interface tasks (TASK-013 to TASK-018)
5. Complete Integration & Testing tasks (TASK-019 to TASK-021)

## Quality Assurance Notes
- Each task should result in code that is PEP8 compliant and fully type-annotated
- All code should be formatted with Black and pass mypy type checking
- Each task should be executed via Claude Code as per the AI-assisted development workflow
- All prompts and outputs should be recorded in CLAUDE.md for reproducibility