from typing import Optional
from src.todo.logic.task_manager import TaskManager


class ConsoleUI:
    """
    Handles user interactions for the console-based todo application.

    Attributes:
        task_manager (TaskManager): The TaskManager instance to interact with
    """

    def __init__(self, task_manager: TaskManager):
        """
        Initialize the ConsoleUI with a TaskManager instance.

        Args:
            task_manager (TaskManager): The TaskManager to interact with
        """
        self.task_manager = task_manager

    def run(self):
        """
        Main application loop that displays menu and processes user input continuously.
        Exits when user selects quit option or triggers keyboard interrupt.
        """
        while True:
            try:
                self.display_menu()
                choice = input("Enter your choice: ").strip()

                if choice == "1":
                    self.handle_add_task()
                elif choice == "2":
                    self.handle_list_tasks()
                elif choice == "3":
                    self.handle_update_task()
                elif choice == "4":
                    self.handle_delete_task()
                elif choice == "5":
                    self.handle_mark_task()
                elif choice == "6":
                    print("Exiting the application. Goodbye!")
                    break
                else:
                    print("Invalid choice. Please enter a number between 1 and 6.")

            except KeyboardInterrupt:
                print("\n\nApplication interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
                print("Please try again.")

    def display_menu(self):
        """Display the main menu options to the user."""
        print("\n" + "="*40)
        print("         CONSOLE TODO APPLICATION")
        print("="*40)
        print("1. Add a new task")
        print("2. List all tasks")
        print("3. Update a task")
        print("4. Delete a task")
        print("5. Mark task as complete/incomplete")
        print("6. Exit")
        print("="*40)

    def handle_add_task(self):
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        try:
            title = input("Enter task title: ").strip()

            if not title:
                print("Error: Task title cannot be empty.")
                return

            description = input("Enter task description: ").strip()

            # Use empty string if no description provided
            if not description:
                description = ""

            task_id = self.task_manager.add_task(title, description)

            if task_id != -1:
                print(f"Task added successfully with ID: {task_id}")
            else:
                print("Failed to add task. Please check your input.")
        except Exception as e:
            print(f"An error occurred while adding the task: {e}")
            print("Please try again.")

    def handle_list_tasks(self):
        """Handle listing all tasks."""
        print("\n--- All Tasks ---")
        try:
            incomplete_tasks, completed_tasks = self.task_manager.list_tasks()

            if not incomplete_tasks and not completed_tasks:
                print("No tasks found.")
                return

            if incomplete_tasks:
                print("\nIncomplete Tasks:")
                for task in incomplete_tasks:
                    print(f"  {task}")

            if completed_tasks:
                print("\nCompleted Tasks:")
                for task in completed_tasks:
                    print(f"  {task}")
        except Exception as e:
            print(f"An error occurred while listing tasks: {e}")
            print("Please try again.")

    def handle_update_task(self):
        """Handle updating an existing task."""
        print("\n--- Update Task ---")

        try:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return

            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        try:
            title = input("Enter new task title (leave empty to keep current): ").strip()
            description = input("Enter new task description (leave empty to keep current): ").strip()

            # If inputs are empty, keep the current values
            # We need to get the current task to keep its current values
            incomplete_tasks, completed_tasks = self.task_manager.list_tasks()
            current_task = None

            # Search in incomplete tasks
            for task in incomplete_tasks:
                if task.id == task_id:
                    current_task = task
                    break

            # If not found, search in completed tasks
            if current_task is None:
                for task in completed_tasks:
                    if task.id == task_id:
                        current_task = task
                        break

            if current_task is None:
                print(f"Error: Task with ID {task_id} not found.")
                return

            # Use current values if new values are empty
            if not title:
                title = current_task.title
            if not description:
                description = current_task.description

            success = self.task_manager.update_task(task_id, title, description)

            if success:
                print(f"Task {task_id} updated successfully.")
            else:
                print(f"Failed to update task {task_id}.")
        except Exception as e:
            print(f"An error occurred while updating the task: {e}")
            print("Please try again.")

    def handle_delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")

        try:
            task_id = int(input("Enter task ID to delete: ").strip())
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        try:
            success = self.task_manager.delete_task(task_id)

            if success:
                print(f"Task {task_id} deleted successfully.")
            else:
                print(f"Failed to delete task {task_id}. Task may not exist.")
        except Exception as e:
            print(f"An error occurred while deleting the task: {e}")
            print("Please try again.")

    def handle_mark_task(self):
        """Handle marking a task as complete or incomplete."""
        print("\n--- Mark Task ---")

        try:
            task_id = int(input("Enter task ID to mark: ").strip())
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        try:
            print("Select status:")
            print("1. Mark as complete")
            print("2. Mark as incomplete")

            choice = input("Enter your choice (1 or 2): ").strip()

            if choice == "1":
                success = self.task_manager.mark_complete(task_id)
                if success:
                    print(f"Task {task_id} marked as complete.")
                else:
                    print(f"Failed to mark task {task_id} as complete. Task may not exist.")
            elif choice == "2":
                success = self.task_manager.mark_incomplete(task_id)
                if success:
                    print(f"Task {task_id} marked as incomplete.")
                else:
                    print(f"Failed to mark task {task_id} as incomplete. Task may not exist.")
            else:
                print("Invalid choice. Please enter 1 or 2.")
        except Exception as e:
            print(f"An error occurred while marking the task: {e}")
            print("Please try again.")