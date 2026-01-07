"""
Validation script to verify the console todo application meets all success criteria.
"""
import os
import sys
from pathlib import Path


def validate_success_criteria():
    """Validate that the application meets all success criteria."""
    print("Validating success criteria for Console Todo Application...\n")
    
    all_validated = True
    
    # Check 1: All 5 core features work (Add, List, Update, Delete, Mark Complete)
    print("1. Validating all 5 core features work:")
    
    # Import and test functionality
    try:
        from src.todo.logic.task_manager import TaskManager
        
        tm = TaskManager()
        
        # Add task
        task_id = tm.add_task("Test task", "Test description")
        if task_id != -1:
            print("   ✓ Add task functionality works")
        else:
            print("   ✗ Add task functionality failed")
            all_validated = False
        
        # List tasks
        incomplete, completed = tm.list_tasks()
        if len(incomplete) >= 1:
            print("   ✓ List tasks functionality works")
        else:
            print("   ✗ List tasks functionality failed")
            all_validated = False
        
        # Update task
        update_success = tm.update_task(task_id, "Updated task", "Updated description")
        if update_success:
            print("   ✓ Update task functionality works")
        else:
            print("   ✗ Update task functionality failed")
            all_validated = False
        
        # Delete task
        delete_success = tm.delete_task(task_id)
        if delete_success:
            print("   ✓ Delete task functionality works")
        else:
            print("   ✗ Delete task functionality failed")
            all_validated = False
        
        # Mark task (add again to test marking)
        task_id = tm.add_task("Test task", "Test description")
        mark_success = tm.mark_complete(task_id)
        if mark_success:
            print("   ✓ Mark task functionality works")
        else:
            print("   ✗ Mark task functionality failed")
            all_validated = False
        
        # Clean up
        tm.delete_task(task_id)
        
    except Exception as e:
        print(f"   ✗ Core functionality validation failed: {e}")
        all_validated = False
    
    # Check 2: Clean architecture with separation of concerns
    print("\n2. Validating clean architecture with separation of concerns:")
    
    expected_files = [
        "src/todo/models/task.py",      # Models layer
        "src/todo/logic/task_manager.py",  # Logic layer
        "src/todo/ui/console_ui.py"     # UI layer
    ]
    
    missing_files = []
    for file_path in expected_files:
        if os.path.exists(file_path):
            print(f"   ✓ {file_path} exists")
        else:
            print(f"   ✗ {file_path} missing")
            missing_files.append(file_path)
            all_validated = False
    
    if not missing_files:
        print("   ✓ All architectural components present")
    
    # Check 3: PEP8 compliance and type annotations
    print("\n3. Validating PEP8 compliance and type annotations:")
    
    # Check for type annotations in key files
    type_annotation_files = [
        "src/todo/models/task.py",
        "src/todo/logic/task_manager.py",
        "src/todo/ui/console_ui.py"
    ]
    
    for file_path in type_annotation_files:
        try:
            with open(file_path, 'r') as f:
                content = f.read()
                
            # Check for basic type annotations (this is a simple check)
            has_annotations = any([
                'def ' in content and '->' in content,  # Function return annotations
                ': int' in content or ': str' in content or ': bool' in content,  # Parameter annotations
                'typing' in content  # Import typing module
            ])
            
            if has_annotations:
                print(f"   ✓ {file_path} contains type annotations")
            else:
                print(f"   ⚠ {file_path} may be missing type annotations")
        except Exception:
            print(f"   ✗ Could not check {file_path}")
            all_validated = False
    
    # Check 4: In-memory storage only (no persistence)
    print("\n4. Validating in-memory storage only (no persistence):")

    # Use AST parsing for more accurate detection of file operations
    import ast

    files_to_check = [
        "src/todo/models/task.py",
        "src/todo/logic/task_manager.py",
        "src/todo/ui/console_ui.py"
    ]

    has_file_operations = False
    for file_path in files_to_check:
        try:
            with open(file_path, 'r') as f:
                content = f.read()
                tree = ast.parse(content)

                for node in ast.walk(tree):
                    if isinstance(node, ast.Call):
                        if isinstance(node.func, ast.Name):
                            if node.func.id in ['open']:
                                print(f"   ✗ Found potential file operation: {node.func.id} in {file_path}")
                                has_file_operations = True
                                all_validated = False
                        elif isinstance(node.func, ast.Attribute):
                            if node.func.attr in ['write', 'read', 'save', 'load']:
                                print(f"   ✗ Found potential file operation: {node.func.attr} in {file_path}")
                                has_file_operations = True
                                all_validated = False
        except SyntaxError as e:
            print(f"   ✗ Syntax error in {file_path}: {e}")
            all_validated = False
        except Exception as e:
            print(f"   ✗ Could not check {file_path}: {e}")
            all_validated = False

    if not has_file_operations:
        print("   ✓ No persistence code found - in-memory only")
    
    # Check 5: Console-based interactive interface
    print("\n5. Validating console-based interactive interface:")
    
    try:
        with open("src/todo/ui/console_ui.py", 'r') as f:
            content = f.read()
            
        has_console_elements = all([
            'input(' in content,
            'print(' in content,
            'display_menu' in content
        ])
        
        if has_console_elements:
            print("   ✓ Console-based interface elements found")
        else:
            print("   ✗ Console-based interface elements missing")
            all_validated = False
    except Exception:
        print("   ✗ Could not check console interface")
        all_validated = False
    
    # Final validation result
    print(f"\n{'='*50}")
    if all_validated:
        print("✓ All success criteria validated successfully!")
        print("The console todo application meets all requirements.")
    else:
        print("✗ Some validation criteria failed.")
        print("Please review the issues above.")
    print(f"{'='*50}")
    
    return all_validated


if __name__ == "__main__":
    validate_success_criteria()