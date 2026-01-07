from src.todo.logic.task_manager import TaskManager
from src.todo.ui.console_ui import ConsoleUI


def main():
    """Main entry point for the console-based todo application."""
    # Initialize the TaskManager
    task_manager = TaskManager()
    
    # Initialize the ConsoleUI with the TaskManager
    ui = ConsoleUI(task_manager)
    
    # Start the main application loop
    ui.run()


if __name__ == "__main__":
    main()