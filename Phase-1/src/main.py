"""
Main entry point for the Todo CLI application.
Coordinates authentication, data management, and UI.
"""
try:
    from .auth import AuthManager
    from .data import TaskManager
    from .ui import UIMenu
except ImportError:
    # For when running as a script directly
    from auth import AuthManager
    from data import TaskManager
    from ui import UIMenu


class TodoApp:
    def __init__(self):
        self.auth_manager = AuthManager()
        self.task_manager = TaskManager()
        self.ui = UIMenu()

    def run(self):
        """Main application loop"""
        # Authenticate user
        if not self.auth_manager.authenticate():
            return

        print("\nWelcome to your Todo list!")

        while True:
            self.ui.display_menu()
            user_input = self.ui.get_user_input()

            # Parse the user input to get menu choice
            choice = self.ui.get_menu_choice(user_input)

            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.list_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.toggle_task_status()
            elif choice == '6':
                self.exit_app()
                break
            else:
                self.ui.show_error("Invalid choice. Please enter a number (1-6) or a natural language command.")

    def add_task(self):
        """Add a new task"""
        title = input("Enter task title: ").strip()
        if not title:
            self.ui.show_error("Task title cannot be empty.")
            return

        description = input("Enter task description (optional): ").strip()

        current_user = self.auth_manager.get_current_user()
        task = self.task_manager.add_task(current_user, title, description)

        self.ui.show_confirmation(f"Task '{task.title}' added successfully with ID {task.id}")

    def list_tasks(self):
        """List all tasks"""
        current_user = self.auth_manager.get_current_user()
        tasks = self.task_manager.get_all_tasks(current_user)

        if not tasks:
            self.ui.show_info("No tasks found.")
            return

        print("\n=== Your Tasks ===")
        for task in tasks:
            status = "✔" if task.completed else " "
            print(f"[{status}] ID: {task.id} | {task.title}")
            if task.description:
                print(f"      Description: {task.description}")
        print()

    def update_task(self):
        """Update a task"""
        current_user = self.auth_manager.get_current_user()

        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            self.ui.show_error("Invalid task ID. Please enter a number.")
            return

        task = self.task_manager.get_task_by_id(current_user, task_id)
        if not task:
            self.ui.show_error(f"No task found with ID {task_id}.")
            return

        print(f"Current title: {task.title}")
        new_title = input("Enter new title (or press Enter to keep current): ").strip()
        if not new_title:
            new_title = None

        print(f"Current description: {task.description}")
        new_description = input("Enter new description (or press Enter to keep current): ").strip()
        if not new_description:
            new_description = None

        if self.task_manager.update_task(current_user, task_id, new_title, new_description):
            self.ui.show_confirmation(f"Task {task_id} updated successfully.")
        else:
            self.ui.show_error(f"Failed to update task {task_id}.")

    def delete_task(self):
        """Delete a task"""
        current_user = self.auth_manager.get_current_user()

        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            self.ui.show_error("Invalid task ID. Please enter a number.")
            return

        task = self.task_manager.get_task_by_id(current_user, task_id)
        if not task:
            self.ui.show_error(f"No task found with ID {task_id}.")
            return

        confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/n): ").strip().lower()
        if confirm in ['y', 'yes']:
            if self.task_manager.delete_task(current_user, task_id):
                self.ui.show_confirmation(f"Task '{task.title}' deleted successfully.")
            else:
                self.ui.show_error(f"Failed to delete task {task_id}.")
        else:
            self.ui.show_info("Deletion cancelled.")

    def toggle_task_status(self):
        """Toggle task completion status"""
        current_user = self.auth_manager.get_current_user()

        try:
            task_id = int(input("Enter task ID to toggle: "))
        except ValueError:
            self.ui.show_error("Invalid task ID. Please enter a number.")
            return

        task = self.task_manager.get_task_by_id(current_user, task_id)
        if not task:
            self.ui.show_error(f"No task found with ID {task_id}.")
            return

        self.task_manager.toggle_task_status(current_user, task_id)
        status = "completed" if task.completed else "incomplete"
        self.ui.show_confirmation(f"Task '{task.title}' marked as {status}.")

    def exit_app(self):
        """Exit the application"""
        print("\nThank you for using Todo CLI App. Goodbye!")
        print("Your session has ended.")


def main():
    """Entry point for the application"""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()