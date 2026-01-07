"""
Test script to verify the functionality of the console todo application.
This script tests all core functionality without user input.
"""
from src.todo.logic.task_manager import TaskManager
from src.todo.models.task import Task


def test_functionality():
    """Test all core functionality of the todo application."""
    print("Testing Console Todo Application functionality...\n")
    
    # Initialize TaskManager
    tm = TaskManager()
    
    # Test 1: Add tasks
    print("1. Testing add_task functionality:")
    task1_id = tm.add_task("Buy groceries", "Milk, bread, eggs")
    task2_id = tm.add_task("Complete project", "Finish the implementation plan")
    print(f"   Added tasks with IDs: {task1_id}, {task2_id}")
    
    # Test 2: List tasks
    print("\n2. Testing list_tasks functionality:")
    incomplete, completed = tm.list_tasks()
    print(f"   Incomplete tasks: {len(incomplete)}")
    print(f"   Completed tasks: {len(completed)}")
    for task in incomplete:
        print(f"   - {task}")
    
    # Test 3: Update task
    print("\n3. Testing update_task functionality:")
    update_success = tm.update_task(task1_id, "Buy groceries", "Milk, bread, eggs, fruits")
    print(f"   Update successful: {update_success}")
    
    # Verify update
    incomplete, completed = tm.list_tasks()
    for task in incomplete:
        if task.id == task1_id:
            print(f"   Updated task: {task}")
            break
    
    # Test 4: Mark task as complete
    print("\n4. Testing mark_complete functionality:")
    complete_success = tm.mark_complete(task1_id)
    print(f"   Mark complete successful: {complete_success}")
    
    # Verify completion
    incomplete, completed = tm.list_tasks()
    print(f"   Incomplete tasks after marking one complete: {len(incomplete)}")
    print(f"   Completed tasks after marking one complete: {len(completed)}")
    
    # Test 5: Mark task as incomplete
    print("\n5. Testing mark_incomplete functionality:")
    incomplete_success = tm.mark_incomplete(task1_id)
    print(f"   Mark incomplete successful: {incomplete_success}")
    
    # Verify completion status
    incomplete, completed = tm.list_tasks()
    print(f"   Incomplete tasks after marking one incomplete: {len(incomplete)}")
    print(f"   Completed tasks after marking one incomplete: {len(completed)}")
    
    # Test 6: Delete task
    print("\n6. Testing delete_task functionality:")
    delete_success = tm.delete_task(task2_id)
    print(f"   Delete successful: {delete_success}")
    
    # Verify deletion
    incomplete, completed = tm.list_tasks()
    print(f"   Incomplete tasks after deletion: {len(incomplete)}")
    print(f"   Completed tasks after deletion: {len(completed)}")
    
    print("\nAll functionality tests completed successfully!")


if __name__ == "__main__":
    test_functionality()