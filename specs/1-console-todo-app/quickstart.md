# Quickstart Guide for Console-based Todo Application

## Prerequisites
- Python 3.13+
- UV package manager

## Setup
1. Clone or create the project directory
2. Navigate to the project root
3. Install dependencies using UV:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

## Project Structure
```
todo-app/
├── src/
│   └── todo/
│       ├── __init__.py
│       ├── models/
│       │   ├── __init__.py
│       │   └── task.py
│       ├── logic/
│       │   ├── __init__.py
│       │   └── task_manager.py
│       └── ui/
│           ├── __init__.py
│           └── console_ui.py
├── specs/
├── history/
├── README.md
├── pyproject.toml
└── CLAUDE.md
```

## Running the Application
1. Activate your virtual environment:
   ```bash
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
2. Run the application:
   ```bash
   python -m src.todo.ui.console_ui
   ```

## Using the Application
The application provides a menu-driven interface:
1. Add a new task
2. List all tasks
3. Update a task
4. Delete a task
5. Mark task as complete/incomplete
6. Exit

Follow the on-screen prompts to interact with the application.

## Development
1. All code changes should align with the specifications in the `specs/` directory
2. Follow the clean architecture principles with separation of concerns
3. Ensure all code is type-annotated and PEP8 compliant
4. Use Black for code formatting and mypy for type checking