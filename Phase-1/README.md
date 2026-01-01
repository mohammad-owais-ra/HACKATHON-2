# Todo CLI App

An authenticated, menu-based todo CLI application built with Python 3.12 using a modular architecture.

## Features

- Secure authentication system (login/register with max 3 attempts)
- Menu-driven interface (options 1-6)
- Natural language command support
- Full CRUD operations for todo tasks
- Session-based in-memory storage
- Personalized greetings with variety
- Confirmation for destructive operations

## Requirements

- Python 3.12+
- UV package manager (optional but recommended)

## Setup

1. Clone the repository
2. Install dependencies:
   ```bash
   uv sync  # or pip install -e .
   ```
3. Run the application:
   ```bash
   python run_todo.py
   # or alternatively:
   python -m src.main
   # or if installed with pip/uv:
   todo-cli
   ```

## Usage

1. **Authentication**: Enter your name and password. New users will be registered automatically.
2. **Menu Navigation**: Use menu numbers (1-6) or natural language commands
3. **Natural Language Support**: You can type commands like "add a task", "list tasks", "mark complete", etc.

### Menu Options

1. Add Task - Create a new todo with title and optional description
2. List Tasks - See all your todos with completion status indicators
3. Update Task - Modify existing task title or description by ID
4. Delete Task - Remove a specific task by ID with confirmation
5. Toggle Complete - Mark task complete/incomplete by ID
6. Exit - End session with confirmation message

### Natural Language Commands

- **Add Task**: "add a task", "create task", "new task", "make task"
- **List Tasks**: "list tasks", "show tasks", "view tasks", "display tasks"
- **Update Task**: "update task", "edit task", "modify task", "change task"
- **Delete Task**: "delete task", "remove task", "del task"
- **Toggle Complete**: "toggle complete", "mark complete", "complete task", "finish task"
- **Exit**: "exit", "quit", "bye", "goodbye"

## Architecture

- **Modular Design**:
  - `/src/auth.py` - Authentication management
  - `/src/data.py` - Task storage and manipulation
  - `/src/ui.py` - User interface and menu system
  - `/src/main.py` - Application coordination
- All data is stored in-memory only (no persistent storage)
- User authentication without hardcoding credentials
- Each user has isolated todo list
- Clean, modular Python code following best practices