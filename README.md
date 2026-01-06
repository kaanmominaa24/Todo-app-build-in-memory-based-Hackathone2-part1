# Console-based Todo Application

This is an in-memory console-based Todo application built as Phase I of "The Evolution of Todo" project. It's designed for computer science students and junior developers learning spec-driven, AI-assisted software development.

## Features

- Add tasks with title and description
- List all tasks with status (complete/incomplete)
- Update task details
- Delete tasks by ID
- Mark tasks as complete/incomplete

## Setup

1. Make sure you have Python 3.13+ installed
2. Install UV package manager if not already installed:
   ```bash
   pip install uv
   ```
3. Create a virtual environment and install dependencies:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   uv pip install -e .
   ```
4. Run the application:
   ```bash
   python -m src.todo
   ```

## Usage

The application provides a menu-driven interface:
1. Add a new task
2. List all tasks
3. Update a task
4. Delete a task
5. Mark task as complete/incomplete
6. Exit

Follow the on-screen prompts to interact with the application.

## Architecture

The application follows clean architecture principles with separation of concerns:
- `models/` - Data models (Task entity)
- `logic/` - Business logic (TaskManager service)
- `ui/` - User interface (ConsoleUI)# Todo-app-build-in-memory-based-Hackathone2-part1
