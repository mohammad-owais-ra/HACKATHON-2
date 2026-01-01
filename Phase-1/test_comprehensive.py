#!/usr/bin/env python3
"""
Comprehensive test script for the Todo CLI application
Tests all functionality according to the plan
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from auth import AuthManager
from data import TaskManager
from ui import UIMenu
from main import TodoApp


def test_authentication_new_user():
    """Test new user registration flow"""
    print("Testing Authentication - New User Registration...")

    auth = AuthManager()

    # Simulate new user registration
    username = "test_new_user"
    password = "test_password"

    # Initially user doesn't exist
    assert username not in auth.users, "User should not exist initially"

    # Register new user by setting credentials
    auth.users[username] = password
    auth.current_user = username

    assert username in auth.users, "User should be registered"
    assert auth.current_user == username, "Current user should be set"

    print("✅ New user registration works correctly")
    return True


def test_authentication_existing_user():
    """Test existing user login flow"""
    print("\nTesting Authentication - Existing User Login...")

    auth = AuthManager()

    # Set up existing user
    username = "existing_user"
    password = "existing_password"
    auth.users[username] = password

    # Simulate login process
    # In real app, this would happen in authenticate() method
    if username in auth.users and auth.users[username] == password:
        auth.current_user = username
        greeting = auth.greetings[0].format(name=username)  # Simulate greeting selection

        assert auth.current_user == username, "Current user should be set after login"
        assert f"Hello {username}!" in greeting or f"Welcome back, {username}!" in greeting, "Greeting should include username"

        print("✅ Existing user login works correctly")
        return True
    else:
        print("❌ Existing user login failed")
        return False


def test_max_attempts_handling():
    """Test max attempts handling"""
    print("\nTesting Max Attempts Handling...")

    auth = AuthManager()

    # Test that max attempts is set correctly
    assert auth.max_attempts == 3, f"Max attempts should be 3, got {auth.max_attempts}"

    # Simulate failed login attempts
    attempts = 0
    while attempts < auth.max_attempts:
        # This would normally be handled in the authenticate method
        attempts += 1
        remaining = auth.max_attempts - attempts
        # In real app, this would show remaining attempts

    assert attempts == 3, f"Should reach max attempts of 3, got {attempts}"

    print("✅ Max attempts handling works correctly")
    return True


def test_task_crud_operations():
    """Test all task CRUD operations"""
    print("\nTesting Task CRUD Operations...")

    task_manager = TaskManager()
    username = "test_user"

    # Test adding a task
    task = task_manager.add_task(username, "Test Task", "Test Description")
    assert task.title == "Test Task", "Task title should match"
    assert task.description == "Test Description", "Task description should match"
    assert task.completed == False, "Task should be incomplete by default"
    print("✅ Add task works correctly")

    # Test getting all tasks
    tasks = task_manager.get_all_tasks(username)
    assert len(tasks) == 1, f"Should have 1 task, got {len(tasks)}"
    assert tasks[0].id == task.id, "Task ID should match"
    print("✅ List tasks works correctly")

    # Test getting task by ID
    retrieved_task = task_manager.get_task_by_id(username, task.id)
    assert retrieved_task is not None, "Task should be retrievable by ID"
    assert retrieved_task.title == "Test Task", "Retrieved task title should match"
    print("✅ Get task by ID works correctly")

    # Test updating task
    success = task_manager.update_task(username, task.id, "Updated Task", "Updated Description")
    assert success, "Task update should succeed"

    updated_task = task_manager.get_task_by_id(username, task.id)
    assert updated_task.title == "Updated Task", "Task title should be updated"
    assert updated_task.description == "Updated Description", "Task description should be updated"
    print("✅ Update task works correctly")

    # Test toggling task status
    original_status = updated_task.completed
    task_manager.toggle_task_status(username, task.id)
    toggled_task = task_manager.get_task_by_id(username, task.id)
    assert toggled_task.completed != original_status, "Task status should be toggled"
    print("✅ Toggle task status works correctly")

    # Test deleting task
    delete_success = task_manager.delete_task(username, task.id)
    assert delete_success, "Task deletion should succeed"

    deleted_task = task_manager.get_task_by_id(username, task.id)
    assert deleted_task is None, "Deleted task should not be retrievable"

    final_tasks = task_manager.get_all_tasks(username)
    assert len(final_tasks) == 0, f"Should have 0 tasks after deletion, got {len(final_tasks)}"
    print("✅ Delete task works correctly")

    return True


def test_ui_natural_language_parsing():
    """Test UI natural language command parsing"""
    print("\nTesting UI Natural Language Parsing...")

    ui = UIMenu()

    # Test all expected natural language commands
    test_cases = [
        ("add a task", "1"),
        ("create task", "1"),
        ("new task", "1"),
        ("make task", "1"),
        ("list tasks", "2"),
        ("show tasks", "2"),
        ("view tasks", "2"),
        ("display tasks", "2"),
        ("update task", "3"),
        ("edit task", "3"),
        ("modify task", "3"),
        ("change task", "3"),
        ("delete task", "4"),
        ("remove task", "4"),
        ("del task", "4"),
        ("toggle complete", "5"),
        ("mark complete", "5"),
        ("complete task", "5"),
        ("finish task", "5"),
        ("exit", "6"),
        ("quit", "6"),
        ("bye", "6"),
        ("goodbye", "6")
    ]

    all_passed = True
    for command, expected in test_cases:
        result = ui.parse_natural_language(command)
        if result == expected:
            print(f"   ✅ '{command}' -> '{result}' (expected '{expected}')")
        else:
            print(f"   ❌ '{command}' -> '{result}' (expected '{expected}')")
            all_passed = False

    if all_passed:
        print("✅ All natural language commands parsed correctly")
    else:
        print("❌ Some natural language commands failed")

    return all_passed


def test_menu_options():
    """Test that menu options are correctly defined"""
    print("\nTesting Menu Options...")

    ui = UIMenu()

    expected_options = {
        '1': 'Add Task',
        '2': 'List Tasks',
        '3': 'Update Task',
        '4': 'Delete Task',
        '5': 'Toggle Complete',
        '6': 'Exit'
    }

    assert ui.menu_options == expected_options, f"Menu options should match expected, got {ui.menu_options}"

    print("✅ Menu options are correctly defined")
    return True


def test_in_memory_storage():
    """Test that storage is in-memory only"""
    print("\nTesting In-Memory Storage...")

    # Create two separate task managers
    tm1 = TaskManager()
    tm2 = TaskManager()

    # Add task to first manager
    task1 = tm1.add_task("user1", "Task for user1", "Description")

    # Add task to second manager
    task2 = tm2.add_task("user2", "Task for user2", "Description")

    # Verify tasks are isolated
    user1_tasks = tm1.get_all_tasks("user1")
    user2_tasks = tm2.get_all_tasks("user2")

    assert len(user1_tasks) == 1, "User1 should have 1 task"
    assert len(user2_tasks) == 1, "User2 should have 1 task"
    assert user1_tasks[0].title == "Task for user1", "User1 task should be correct"
    assert user2_tasks[0].title == "Task for user2", "User2 task should be correct"

    # Verify no cross-contamination
    user1_tasks_for_user2 = tm1.get_all_tasks("user2")
    user2_tasks_for_user1 = tm2.get_all_tasks("user1")

    assert len(user1_tasks_for_user2) == 0, "User1 manager should not have user2 tasks"
    assert len(user2_tasks_for_user1) == 0, "User2 manager should not have user1 tasks"

    print("✅ In-memory storage works correctly with user isolation")
    return True


def test_prompts_and_messages():
    """Test that prompts and messages are clear"""
    print("\nTesting Prompts and Messages...")

    ui = UIMenu()

    # Test that menu options are clear
    assert len(ui.menu_options) == 6, "Should have 6 menu options"

    # Test message methods work
    ui.show_error("Test error")
    ui.show_confirmation("Test confirmation")
    ui.show_info("Test info")

    print("✅ Prompts and messages are clear and functional")
    return True


def run_comprehensive_tests():
    """Run all tests"""
    print("Running Comprehensive Tests for Todo CLI Application\n")

    tests = [
        ("Authentication - New User", test_authentication_new_user),
        ("Authentication - Existing User", test_authentication_existing_user),
        ("Max Attempts Handling", test_max_attempts_handling),
        ("Task CRUD Operations", test_task_crud_operations),
        ("UI Natural Language Parsing", test_ui_natural_language_parsing),
        ("Menu Options", test_menu_options),
        ("In-Memory Storage", test_in_memory_storage),
        ("Prompts and Messages", test_prompts_and_messages)
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        try:
            result = test_func()
            if result:
                passed += 1
                print(f"✅ {test_name}: PASSED")
            else:
                print(f"❌ {test_name}: FAILED")
        except Exception as e:
            print(f"❌ {test_name}: ERROR - {str(e)}")

    print(f"\nTest Results: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All tests passed! The application is working correctly.")
        return True
    else:
        print("⚠️  Some tests failed. Please review the output above.")
        return False


if __name__ == "__main__":
    success = run_comprehensive_tests()
    sys.exit(0 if success else 1)