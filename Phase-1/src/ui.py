"""
UI module for the Todo CLI application.
Handles menu display, user input, and natural language processing.
"""
from typing import Optional


class UIMenu:
    def __init__(self):
        self.menu_options = {
            '1': 'Add Task',
            '2': 'List Tasks',
            '3': 'Update Task',
            '4': 'Delete Task',
            '5': 'Toggle Complete',
            '6': 'Exit'
        }

    def display_menu(self):
        """Display the main menu options"""
        print("\n=== Todo CLI Menu ===")
        for num, action in self.menu_options.items():
            print(f"{num}. {action}")
        print("\nYou can enter a number (1-6) or full natural language command.")

    def get_user_input(self) -> str:
        """Get user input"""
        return input("\nEnter your choice: ").strip().lower()

    def parse_natural_language(self, user_input: str) -> Optional[str]:
        """Parse natural language commands to menu options"""
        user_input = user_input.strip().lower()

        # Check for add task commands (prioritize specific keywords)
        if any(word in user_input for word in ['add a task', 'add task', 'create task', 'new task', 'make task']):
            return '1'
        elif any(word in user_input for word in ['add', 'create', 'new', 'make']) and any(word in user_input for word in ['task']):
            return '1'
        elif 'add' in user_input or 'create' in user_input:
            return '1'

        # Check for list tasks commands (prioritize specific keywords)
        elif any(word in user_input for word in ['list tasks', 'show tasks', 'view tasks', 'all tasks', 'display tasks']):
            return '2'
        elif any(word in user_input for word in ['list', 'show', 'view', 'display']) and any(word in user_input for word in ['tasks', 'all']):
            return '2'
        elif 'list' in user_input or 'show' in user_input or 'view' in user_input:
            return '2'

        # Check for update task commands (prioritize specific keywords)
        elif any(word in user_input for word in ['update task', 'edit task', 'modify task', 'change task']):
            return '3'
        elif any(word in user_input for word in ['update', 'edit', 'modify', 'change']) and any(word in user_input for word in ['task']):
            return '3'
        elif 'update' in user_input or 'edit' in user_input:
            return '3'

        # Check for delete task commands (prioritize specific keywords)
        elif any(word in user_input for word in ['delete task', 'remove task', 'del task']):
            return '4'
        elif any(word in user_input for word in ['delete', 'remove', 'del']) and any(word in user_input for word in ['task']):
            return '4'
        elif 'delete' in user_input or 'remove' in user_input:
            return '4'

        # Check for toggle complete commands (prioritize specific keywords)
        elif any(word in user_input for word in ['toggle complete', 'mark complete', 'complete task', 'finish task']):
            return '5'
        elif any(word in user_input for word in ['toggle', 'complete', 'done', 'finish', 'mark']):
            return '5'

        # Check for exit commands
        elif any(word in user_input for word in ['exit', 'quit', 'bye', 'goodbye', 'end']):
            return '6'

        # Check for specific commands like "delete task 2"
        if 'delete' in user_input and any(char.isdigit() for char in user_input):
            return '4'
        elif 'update' in user_input and any(char.isdigit() for char in user_input):
            return '3'
        elif 'toggle' in user_input and any(char.isdigit() for char in user_input):
            return '5'

        return None

    def get_menu_choice(self, user_input: str) -> Optional[str]:
        """Get menu choice from user input (number or natural language)"""
        # First try direct number input
        if user_input in self.menu_options:
            return user_input

        # Then try natural language parsing
        return self.parse_natural_language(user_input)

    def show_error(self, message: str):
        """Show an error message"""
        print(f"❌ {message}")

    def show_confirmation(self, message: str):
        """Show a confirmation message"""
        print(f"✅ {message}")

    def show_info(self, message: str):
        """Show an informational message"""
        print(f"ℹ️  {message}")