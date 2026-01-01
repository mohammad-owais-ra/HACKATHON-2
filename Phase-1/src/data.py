"""
Data module for the Todo CLI application.
Handles task storage, retrieval, and manipulation in memory.
"""
from typing import Dict, List, Optional


class Task:
    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    def __str__(self):
        status = "✔" if self.completed else " "
        return f"[{status}] ID: {self.id} | {self.title}"

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }


class TaskManager:
    def __init__(self):
        self.tasks: Dict[str, List[Task]] = {}  # User -> tasks mapping
        self.next_id = 1

    def _get_user_tasks(self, username: str) -> List[Task]:
        """Get tasks for a specific user"""
        if username not in self.tasks:
            self.tasks[username] = []
        return self.tasks[username]

    def add_task(self, username: str, title: str, description: str = "") -> Task:
        """Add a new task for the user"""
        user_tasks = self._get_user_tasks(username)

        # Find next available ID
        used_ids = {task.id for task in user_tasks}
        task_id = self.next_id
        while task_id in used_ids:
            task_id += 1
        self.next_id = task_id + 1  # Update next_id for future tasks

        task = Task(task_id, title, description, False)
        user_tasks.append(task)
        return task

    def get_all_tasks(self, username: str) -> List[Task]:
        """Get all tasks for the user"""
        return self._get_user_tasks(username)

    def get_task_by_id(self, username: str, task_id: int) -> Optional[Task]:
        """Get a specific task by ID"""
        user_tasks = self._get_user_tasks(username)
        for task in user_tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, username: str, task_id: int, title: str = None, description: str = None) -> bool:
        """Update a task's title or description"""
        task = self.get_task_by_id(username, task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            return True
        return False

    def delete_task(self, username: str, task_id: int) -> bool:
        """Delete a task by ID"""
        user_tasks = self._get_user_tasks(username)
        for i, task in enumerate(user_tasks):
            if task.id == task_id:
                del user_tasks[i]
                return True
        return False

    def toggle_task_status(self, username: str, task_id: int) -> bool:
        """Toggle a task's completion status"""
        task = self.get_task_by_id(username, task_id)
        if task:
            task.completed = not task.completed
            return True
        return False