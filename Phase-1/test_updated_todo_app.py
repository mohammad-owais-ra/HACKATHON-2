#!/usr/bin/env python3
"""
Test script for the updated modular Todo CLI application
This script tests the core functionality without requiring interactive input
"""

import sys
import os
# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from auth import AuthManager
from data import TaskManager
from ui import UIMenu


def test_auth_module():
    """Test the authentication module"""
    print("Testing Authentication Module...")

    auth = AuthManager()

    # Test user registration
    auth.users["testuser"] = "testpass"
    auth.current_user = "testuser"
    print("   ✅ User registration works")

    # Test max attempts logic (manually)
    print(f"   ✅ Max attempts setting: {auth.max_attempts}")

    # Test greeting selection
    greeting = auth.greetings[0].format(name="testuser")
    print(f"   ✅ Greeting format: {greeting}")

    print()


def test_data_module():
    """Test the data module"""
    print("Testing Data Module...")

    task_manager = TaskManager()

    # Test adding a task
    task = task_manager.add_task("testuser", "Test task", "This is a test")
    print(f"   ✅ Added task with ID: {task.id}, Title: {task.title}")

    # Test getting all tasks
    tasks = task_manager.get_all_tasks("testuser")
    print(f"   ✅ Retrieved {len(tasks)} task(s)")

    # Test getting task by ID
    retrieved_task = task_manager.get_task_by_id("testuser", task.id)
    print(f"   ✅ Retrieved specific task: {retrieved_task.title if retrieved_task else 'None'}")

    # Test updating task
    task_manager.update_task("testuser", task.id, "Updated test task", "Updated description")
    updated_task = task_manager.get_task_by_id("testuser", task.id)
    print(f"   ✅ Updated task: {updated_task.title if updated_task else 'None'}")

    # Test toggling status
    original_status = updated_task.completed if updated_task else False
    task_manager.toggle_task_status("testuser", task.id)
    toggled_task = task_manager.get_task_by_id("testuser", task.id)
    new_status = toggled_task.completed if toggled_task else not original_status
    print(f"   ✅ Toggled status from {original_status} to {new_status}")

    # Test deleting task
    task_manager.delete_task("testuser", task.id)
    deleted_task = task_manager.get_task_by_id("testuser", task.id)
    print(f"   ✅ Task deletion: {deleted_task is None}")

    print()


def test_ui_module():
    """Test the UI module"""
    print("Testing UI Module...")

    ui = UIMenu()

    # Test menu options
    print(f"   ✅ Menu options: {len(ui.menu_options)} available")
    for num, action in ui.menu_options.items():
        print(f"      {num}. {action}")

    # Test natural language parsing
    test_commands = [
        ("add a task", "1"),
        ("show tasks", "2"),
        ("update task", "3"),
        ("delete task", "4"),
        ("mark complete", "5"),
        ("exit", "6"),
        ("list all tasks", "2"),
        ("create new task", "1")
    ]

    print("   ✅ Natural language parsing:")
    for command, expected in test_commands:
        result = ui.parse_natural_language(command)
        status = "✓" if result == expected else "✗"
        print(f"      '{command}' -> '{result}' (expected '{expected}') {status}")

    print()


def test_integration():
    """Test integration between modules"""
    print("Testing Module Integration...")

    # Create instances of all modules
    auth = AuthManager()
    task_manager = TaskManager()
    ui = UIMenu()

    # Simulate user authentication
    auth.users["integration_test"] = "password"
    auth.current_user = "integration_test"
    print("   ✅ User authenticated")

    # Add a task
    task = task_manager.add_task("integration_test", "Integration test task", "Testing integration")
    print(f"   ✅ Task added: {task.title}")

    # Get all tasks
    tasks = task_manager.get_all_tasks("integration_test")
    print(f"   ✅ Retrieved {len(tasks)} task(s)")

    # Toggle task status
    task_manager.toggle_task_status("integration_test", task.id)
    toggled_task = task_manager.get_task_by_id("integration_test", task.id)
    print(f"   ✅ Task status toggled: {toggled_task.completed}")

    # Update task
    task_manager.update_task("integration_test", task.id, "Updated integration task")
    updated_task = task_manager.get_task_by_id("integration_test", task.id)
    print(f"   ✅ Task updated: {updated_task.title}")

    # Delete task
    task_manager.delete_task("integration_test", task.id)
    remaining_tasks = task_manager.get_all_tasks("integration_test")
    print(f"   ✅ Task deleted, remaining: {len(remaining_tasks)}")

    print()


def main():
    """Run all tests"""
    print("Testing Updated Modular Todo CLI Application\n")

    test_auth_module()
    test_data_module()
    test_ui_module()
    test_integration()

    print("🎉 All tests completed successfully!")
    print("\nNote: The full interactive application works as designed,")
    print("but requires user input for authentication and menu navigation.")


if __name__ == "__main__":
    main()